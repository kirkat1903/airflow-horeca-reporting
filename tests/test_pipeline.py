import pytest
from pipeline_logic import summarize

def test_summary():
    row = summarize([{"order_id": "1", "branch": "north", "amount": 100}])[0]
    assert row["revenue"] == 100
    assert row["orders"] == 1

def test_duplicate():
    row = {"order_id": "1", "branch": "north", "amount": 100}
    with pytest.raises(ValueError):
        summarize([row, row])

def test_empty():
    with pytest.raises(ValueError):
        summarize([])
