"""Validator tests 2023-11-15"""
import pytest, pandas as pd
from src.validators.schema import SchemaValidator, ColumnSpec
from src.validators.sla import RowCountChecker, SLASpec
from src.validators.freshness import check_freshness
from datetime import datetime, timezone, timedelta

def test_schema_null_check():
    spec = {"age": ColumnSpec(dtype="int64", nullable=False)}
    df = pd.DataFrame({"age": [1, None, 3]})
    errs = SchemaValidator(spec).validate(df)
    assert "age" in errs

def test_sla_too_few():
    r = RowCountChecker(SLASpec(min_rows=100)).check(pd.DataFrame({"x": range(5)}))
    assert not r["ok"]

def test_freshness_ok():
    df = pd.DataFrame({"ts": [datetime.now(timezone.utc) - timedelta(hours=1)]})
    assert check_freshness(df, "ts", max_age_hours=2)["ok"]

def test_freshness_stale():
    df = pd.DataFrame({"ts": [datetime.now(timezone.utc) - timedelta(hours=30)]})
    assert not check_freshness(df, "ts", max_age_hours=24)["ok"]
