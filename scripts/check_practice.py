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
TYPES = {"sql", "combined", "inspection", "operations", "debugging", "conceptual", "interpretation"}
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


def check(folder):
    status = data(folder / "generation_status.json")
    graph = data(ROOT / "curriculum/concept_dependencies.json")
    concepts = data(ROOT / "curriculum/concept_inventory.json")
    positions = {r["id"]: r["position"] for r in concepts}
    selected = {r["position"] for r in concepts if r["module"] == status["module"]}
    plans = [a for a in data(ROOT / "curriculum/assessment_manifest.json") if a["after"] in selected]
    ledger = [json.loads(line) for line in text(folder / "questions.jsonl").splitlines()]
    index = folder / "practice_index.md"
    pages = [ROOT / "README.md", index, ROOT / "curriculum/question_generation_rules.md"]
    expected = [(a["id"], a["allocation"]) for a in plans]
    errors, warnings = [], []
    if expected != [(e["id"], e["allocation"]) for e in status["completed"]]:
        return ["assessment order, ID or allocation mismatch"], []
    if [e["file"] for e in status["completed"]] != re.findall(r"^\| \d+ \| \[.*?\]\((.*?)\)", text(index), re.M):
        errors.append("index order")
    tables = schema()
    namespaces = {k.split(".")[0] for k in tables}
    seen, bodies, types = [], [], Counter()
    env = status["environment"]
    for a, entry in zip(plans, status["completed"]):
        path = folder / entry["file"]
        pages.append(path)
        content = text(path)
        preface = content.split("\n## ", 1)[0]
        sid = a["id"]
        if digest(content) != entry["sha256"] or f"**Assessment** · {sid}\n" not in preface:
            errors.append(sid + " file hash or header mismatch")
        if LEAK.search(preface) or env not in preface or a["gates"]:
            errors.append(sid + " header or release gate")
        allowed = closure(a["members"], graph)
        if any(positions[k] > a["after"] for k in allowed):
            errors.append(sid + " forward dependency")
        expected_ids = [(f"{sid}-{d[0].upper()}{j:02}", d) for d, count in a["allocation"].items()
                        for j in range(1, count + 1)]
        sections = re.findall(r"^## (.+)$", content, re.M)
        tasks = re.findall(r"^### (\S+) · (.+)\n\n\*\*Task\*\* (.+)$", content, re.M)
        if (sections != list(BANDS.values()) or len(tasks) != len(expected_ids)
                or content.count("**Task**") != len(tasks) or content.count("\n### ") != len(tasks)):
            errors.append(sid + " structure or slot count")
        practical = 0
        covered = set()
        for (qid, band, task), (key, level) in zip(tasks, expected_ids):
            if len(seen) >= len(ledger):
                return errors + ["short catalog"], warnings
            record = ledger[len(seen)]
            seen.append(qid)
            bodies.append((qid, task))
            typ = record["task_type"]
            types[typ] += 1
            practical += typ in {"sql", "combined"}
            ids = set(record["concept_ids"])
            covered.update(ids)
            if (qid != key or band != BANDS[level] or typ not in TYPES or len(task) < 30
                    or not ids or not ids <= set(a["members"])
                    or set(record["prerequisite_ids"]) != closure(ids, graph) - ids
                    or record["revision_version"] < 1):
                errors.append(qid + " invalid slot or dependency")
            compare = dict(question_id=key, assessment_id=sid, module_id=status["module"],
                           difficulty=level, environment=env, question_file=path.relative_to(ROOT).as_posix(),
                           content_hash=digest(preface + "\n" + band + "\n" + task), validation_status="validated")
            if any(record.get(k) != v for k, v in compare.items()):
                errors.append(qid + " catalog mismatch")
            errors.extend(qid + " " + s for s in inspect_task(task, tables, namespaces))
            if ("category codes" in task.lower() and "CategoryId" not in task
                    or re.search(r"\bbilling\b.*AddressId|revenue.*AttemptedAt", task, re.I)):
                warnings.append(qid + " review field meaning")
        if covered != set(a["members"]):
            errors.append(sid + " uncovered objectives")
        if sid in status["writing_assessments"] and practical < .85 * len(expected_ids):
            errors.append(sid + " practical share below 85%")
    if len(set(seen)) != len(seen) or not len(seen) == len(ledger) == status["questions"] == status["planned"]:
        errors.append("catalog or ID count")
    if len({" ".join(t.lower().split()) for _, t in bodies}) != len(seen):
        errors.append("duplicate task")
    if dict(types) != status["task_counts"]:
        errors.append("task totals")
    for path in pages:
        errors.extend(links(path))
    names = {v.lower() for t, fields in tables.items() for v in (*t.split("."), *fields)}
    summary = signals(bodies, names)
    for k, hits in summary.items():
        if hits:
            warnings.append(f"{k} — {len(hits)} candidates, first example {hits[0][:2]}")
    print(len(plans), "sets,", len(seen), "slots,", dict(types), "peak phrase", len(next(iter(summary["phrases"]), [])))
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
