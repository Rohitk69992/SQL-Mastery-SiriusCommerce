"""Small offline regression cases for the public bank checker."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_practice import closure, inspect_task, links, schema, signals


def test_scope():
    assert closure(["c"], {"c": ["b"], "b": ["a"], "a": []}) == {"a", "b", "c"}


def test_schema_and_publication():
    catalog = schema()
    assert len(catalog) == 62
    assert "PercentOff" in catalog["marketing.Coupons"]
    issues = lambda s: list(inspect_task(s, catalog, {"marketing"}))
    assert not issues("Record marketing.Coupons.PercentOff.")
    assert issues("Inspect marketing.Coupons.FictionalField.")
    assert issues("Inspect marketing.Absent.")
    assert issues("Answer key: withheld")


def test_editorial_signals():
    hits = signals([("a", "Record Score for lane 4."), ("b", "Record Qty for lane 8.")], {"score", "qty"})
    assert hits["templates"] == [["a", "b"]]


def test_broken_link(tmp_path):
    p = tmp_path / "fixture.md"
    p.write_text("[Missing](absent.md)", encoding="utf8")
    assert list(links(p))


def test_rejects_verbal_deliverables():
    from check_practice import card_issues
    card = ("### Q001 — Sales file\n\n**Difficulty** · Basic\n\n**Source** · sales.Orders"
            "\n\n**Problem** · Write a query. Return one order record.\n\n**Expected output** · Id")
    assert not list(card_issues(card))
    assert list(card_issues(card.replace("Return one order record.", "Explain the order.")))
    assert list(card_issues(card.replace("Write a query.", "Discuss the grid.")))
