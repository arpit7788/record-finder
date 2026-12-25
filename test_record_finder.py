from record_finder import DEMO_INVENTORY, DEMO_REQUESTS, match, normalize

def test_demo_reconciles():
    matches, exceptions, summary = match(DEMO_REQUESTS, DEMO_INVENTORY)
    assert summary == {"requested": 4, "matched": 2, "missing": 1, "duplicate": 1}
    assert len(matches) + len(exceptions) == summary["requested"]

def test_normalization():
    assert normalize("  rec-001 ") == "REC-001"
    matches, _, _ = match([("R1", " rec-001")], [("REC-001", "a.pdf")])
    assert matches[0]["file_name"] == "a.pdf"

def test_missing_and_duplicate_are_exceptions():
    _, exceptions, _ = match(
        [("R1", "A"), ("R2", "B")],
        [("B", "b1.pdf"), ("B", "b2.pdf")],
    )
    assert {e["issue"] for e in exceptions} == {"missing", "duplicate"}
