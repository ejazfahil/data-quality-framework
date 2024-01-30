"""Freshness check 2024-01-30"""
from datetime import datetime, timezone
import pandas as pd

def check_freshness(df: pd.DataFrame, ts_col: str, max_age_hours: float = 24):
    if ts_col not in df.columns: return {"ok": False, "reason": f"{ts_col} missing"}
    latest = pd.to_datetime(df[ts_col]).max()
    if latest.tzinfo is None: latest = latest.replace(tzinfo=timezone.utc)
    age_h = (datetime.now(timezone.utc) - latest).total_seconds() / 3600
    ok = age_h <= max_age_hours
    return {"ok": ok, "latest": str(latest), "age_hours": round(age_h, 2),
            "reason": None if ok else f"data is {age_h:.1f}h old (max {max_age_hours}h)"}
