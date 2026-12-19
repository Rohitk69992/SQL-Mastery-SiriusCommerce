"""Course scheduling policy, independent of any learner responses."""

ORDER = ("select literal source project alias ta distinct expr order ties top withties "
         "page arith add unary subtract multiply divide mod").split()
FOUNDATIONS = ["TS-" + s.upper() for s in ORDER]
BUDGETS = dict(zip(FOUNDATIONS, [
    12, 20, 12, 24, 20, 16, 32, 16, 32, 32, 40, 24, 40, 24, 20, 12, 20, 40, 40, 20
], strict=True))
# End position and smallest scheduled block. A remainder can discharge several widths.
MIXED = {
    (2, 2): 12, (4, 2): 16, (4, 4): 16, (6, 2): 20, (8, 2): 16,
    (8, 4): 20, (8, 8): 24, (10, 2): 24, (12, 2): 32, (12, 4): 32,
    (14, 2): 20, (16, 2): 16, (16, 4): 24, (16, 8): 32, (16, 16): 32,
    (18, 2): 32, (20, 2): 32, (20, 4): 32,
}


def align(rows, modules, split):
    first = next(iter(modules))
    optional = set(modules[first]) - set(FOUNDATIONS)
    modules[first] = FOUNDATIONS.copy()
    result = {}
    for keys in modules.values():
        for key in keys:
            row = rows[key]
            row["previous_position"] = row["position"]
            row["position"] = len(result) + 1
            row["optional_reference_ids"] = [k for k in row["prerequisites"] if k in optional]
            deps = [k for k in row["prerequisites"] if k not in optional]
            if key != "TS-SELECT" and not deps:
                deps = ["TS-SELECT"]
            if key == "TS-TOP":
                deps = ["TS-TIES"]
            row["prerequisites"] = deps
            row["submission"] = "executable T-SQL"
            if key in BUDGETS:
                row["allocation"] = split(BUDGETS[key])
                row["allocation_basis"] = "Four balanced bands. Scope limited by distinct executable outcomes."
                row["status"] = "released"
            if key in {"TS-SELECT", "TS-EXPR"}:
                row["objective"] = {
                    "TS-SELECT": "Construct a single result from supplied scalar values",
                    "TS-EXPR": "Combine row-dependent outputs with typed fixed values"
                }[key]
                row["scenario"] = row["objective"] + ". Preserve the requested position and native types."
            result[key] = row
    return result, modules


def slots(plan):
    if plan["kind"] == "revisit":
        return 40
    if plan["coverage"] and plan["after"] <= len(FOUNDATIONS):
        return MIXED[plan["after"], min(c["width"] for c in plan["coverage"])]
    return 40
