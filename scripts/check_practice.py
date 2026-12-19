"""Offline public checks. No solution files, learner state or database access."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import json
import re
from urllib.parse import unquote

from practice_signals import signals

ROOT = Path(__file__).resolve().parents[1]
TYPES = {"sql"}
BANDS = dict(basic="Basic", intermediate="Intermediate", advanced="Advanced", edge="Edge cases and logical traps")
LEAK = re.compile(r"(?i)\b(?:answer key|solution|reference query|hint)\s*[:—]|\bselect\s+.{1,150}?\s+from\s+[\[\w]|\x60{3}|<!--")


def text(path):
    return path.read_text(encoding="utf8")


def data(path):
    return json.loads(text(path))


def digest(value):
    return sha256(value.encode("utf8")).hexdigest()


def closure(ids, graph):
    seen = set(ids)
    pending = list(ids)
    while pending:
        for dep in graph[pending.pop()]:
            if dep not in seen:
                pending.append(dep)
                seen.add(dep)
    return seen


def schema():
    sections = re.split(r"^### ([\w.]+)\n", text(ROOT / "docs/dictionary.md"), flags=re.M)
    return {name: set(re.findall(r"^\| (\w+) \| \w+.*? \| (?:Yes|No) \|", spec, re.M))
            for name, spec in zip(sections[1::2], sections[2::2])}


def links(path):
    for ref in re.findall(r"\]\(([^)]+)\)", text(path)):
        if re.match(r"https?://", ref):
            continue
        dest, _, anchor = ref.partition("#")
        target = (path.parent / unquote(dest)).resolve() if dest else path
        if not target.is_relative_to(ROOT) or not target.exists():
            yield f"{path.name} missing link {ref}"
        elif anchor and target.is_file():
            slugs = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                     for h in re.findall(r"^#+ (.+)$", text(target), re.M)]
            if anchor not in slugs:
                yield f"{path.name} missing anchor {ref}"


def inspect_task(task, tables, namespaces):
    if LEAK.search(task):
        yield "possible answer disclosure"
    for tb, col in re.findall(r"\b(\w+\.\w+)(?:\.(\w+))?", task):
        if tb.split(".")[0] in namespaces:
            if tb not in tables or (col and col not in tables[tb]):
                yield f"unknown object or field {tb}.{col}"


VERBAL = re.compile(r"(?i)\b(explain|assess whether|describe why|state whether|report whether|identify which|in words|give a reason|define the term|what is|justify|discuss|essay)\b")
CARD = re.compile(
    r"### Q(\d{3}) — (.+)\n\n\*\*Difficulty\*\* · (.+)\n\n"
    r"\*\*Source\*\* · (.+)\n\n\*\*Problem\*\* · Write a query\. (.+)\n\n"
    r"\*\*Expected output\*\* · (.+)(?:\n\n\*\*Illustrative example\*\* · Synthetic data only\. (.+))?"
)


def card_issues(card):
    if not CARD.fullmatch(card):
        yield "missing coding contract"
    if VERBAL.search(card) or LEAK.search(card):
        yield "verbal prompt or answer exposure"


def definitions():
    parts = re.split(r"^### ([\w.]+)\n", text(ROOT / "docs/dictionary.md"), flags=re.M)
    fields = {}
    for tb, section in zip(parts[1::2], parts[2::2]):
        fields[tb] = {k: ty + (" NULL" if nullable == "Yes" else "")
                      for k, ty, nullable in re.findall(r"^\| (\w+) \| ([^|]+) \| (Yes|No) \|", section, re.M)}
    return fields


def check(folder):
    status = data(folder / "generation_status.json")
    graph = data(ROOT / "curriculum/concept_dependencies.json")
    concepts = data(ROOT / "curriculum/concept_inventory.json")
    selected = {r["position"] for r in concepts if r["module"] == status["module"]}
    plans = [a for a in data(ROOT / "curriculum/assessment_manifest.json") if a["after"] in selected]
    ledger = [json.loads(line) for line in text(folder / "questions.jsonl").splitlines()]
    index = text(folder / "practice_index.md")
    files = [e["file"] for e in status["completed"]]
    if len(files) != len(plans) or files != re.findall(r"^\| \d+ \| \[.*?\]\((.*?)\)", index, re.M):
        return ["index schedule"], []
    errors, warnings, seen, bodies = [], [], set(), []
    tables = definitions()
    namespaces = {t.split(".")[0] for t in tables}
    published = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*.md")
                       if p.name != "practice_index.md")
    if published != sorted(files):
        errors.append("unexpected or missing practical files")
    for a, entry in zip(plans, status["completed"]):
        path = folder / entry["file"]
        raw = text(path)
        prefix = raw.split("\n## ", 1)[0].strip()
        common = prefix.split("\n\n")[-1]
        sid = a["id"]
        if (sid != entry["id"] or entry["allocation"] != a["allocation"] or a["gates"]
                or status["environment"] not in prefix or digest(raw) != entry["sha256"]
                or LEAK.search(prefix)):
            errors.append(sid + " header, allocation, hash or gate")
        expected = [level for level, count in a["allocation"].items() for _ in range(count)]
        slots = re.split(r"(?m)^## (Basic|Intermediate|Advanced|Edge)\n", raw)
        if slots[1::2] != [b.title() for b in BANDS]:
            errors.append(sid + " missing bands")
        allowed = {r["id"] for r in concepts if r["position"] <= a["after"]}
        covered = set()
        number = 0
        for band, group in zip(slots[1::2], slots[2::2]):
            cards = re.split(r"(?m)\n(?=### Q)", group.strip())
            if len(cards) != a["allocation"][band.lower()]:
                errors.append(sid + " difficulty distribution")
            for card in cards:
                card = card.strip()
                number += 1
                if len(bodies) >= len(ledger):
                    return errors + ["short catalog"], warnings
                r = ledger[len(bodies)]
                key = r["question_id"]
                if key in seen:
                    errors.append(key + " duplicate ID")
                seen.add(key)
                errors.extend(key + " " + issue for issue in card_issues(card))
                found = CARD.fullmatch(card)
                if not found:
                    return errors + [key + " invalid format"], warnings
                n, title, level, source, problem, shape, example = found.groups()
                bodies.append((key, problem))
                ids = set(r["concept_ids"])
                covered.update(ids)
                if (not ids or not ids <= set(a["members"]) or closure(ids, graph) - allowed
                        or set(r["prerequisite_ids"]) != allowed - ids
                        or int(n) != number or level != BANDS[band.lower()] or not shape
                        or not key.startswith(sid + "-") or len(problem) < 20):
                    errors.append(key + " scope, output or numbering")
                values = dict(assessment_id=sid, module_id=status["module"], number=number,
                              difficulty=band.lower(), task_type="sql", track=a["kind"],
                              unlock_after=a["after"], environment=status["environment"],
                              question_file=path.relative_to(ROOT).as_posix(),
                              content_hash=digest(common + "\n" + card), validation_status="validated")
                if any(r.get(k) != v for k, v in values.items()):
                    errors.append(key + " metadata")
                if a["kind"] == "revisit" and (not r.get("revisit_of") or not set(r["revisit_of"]) <= allowed):
                    errors.append(key + " revisit")
                tb, fields = r["source_table"], r["source_columns"]
                if tb:
                    if tb not in tables or not fields or not set(fields) <= tables[tb].keys():
                        errors.append(key + " unknown source")
                    elif source != chr(96) + tb + chr(96) + " · " + " · ".join(
                            chr(96) + f"{k} {tables[tb][k]}" + chr(96) for k in fields):
                        errors.append(key + " schema discrepancy")
                elif fields or not source.startswith("No table"):
                    errors.append(key + " missing source")
                errors.extend(key + " " + err for err in inspect_task(problem, tables, namespaces))
                if re.search(r"category codes|billing.*AddressId|revenue.*AttemptedAt", problem, re.I):
                    warnings.append(key + " verify business role")
        if number != len(expected) or covered != set(a["members"]):
            errors.append(sid + " incomplete coverage")
    if not len(ledger) == len(seen) == status["questions"] == status["planned"] == status["task_counts"]["sql"]:
        errors.append("total")
    if len({" ".join(t.casefold().split()) for _, t in bodies}) != len(bodies):
        errors.append("duplicate problem statement")
    for directory in ("practice", "curriculum", "reports", "reference", "docs"):
        for page in (ROOT / directory).rglob("*.md"):
            errors.extend(links(page))
    for page in ROOT.glob("*.md"):
        errors.extend(links(page))
    names = {k.lower() for t, fs in tables.items() for k in [*t.split("."), *fs]}
    for signal, matches in signals(bodies, names).items():
        if matches:
            warnings.append(f"{signal} — {len(matches)} candidates, e.g. {matches[0][:2]}")
    print(len(plans), "assessments,", len(bodies), "practical tasks")
    return errors, warnings


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("folder", nargs="?", type=Path, default=Path("practice/module_01_foundations"))
    failures, advisories = check((ROOT / cli.parse_args().folder).resolve())
    for label, messages in [("ERROR", failures), ("REVIEW", advisories)]:
        for message in messages[:20]:
            print(label, message)
    print(len(failures), "errors,", len(advisories), "advisories")
    raise SystemExit(bool(failures))
