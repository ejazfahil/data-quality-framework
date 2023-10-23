"""Row count SLA 2023-10-23"""
from dataclasses import dataclass
import pandas as pd

@dataclass
class SLASpec:
    min_rows: int = 0
    max_rows: int = 10_000_000
    warn_if_same_as_yesterday: bool = True

class RowCountChecker:
    def __init__(self, spec: SLASpec): self.spec = spec

    def check(self, df: pd.DataFrame, previous_count: int = None):
        n = len(df)
        issues = []
        if n < self.spec.min_rows: issues.append(f"too few rows: {n} < {self.spec.min_rows}")
        if n > self.spec.max_rows: issues.append(f"too many rows: {n} > {self.spec.max_rows}")
        if self.spec.warn_if_same_as_yesterday and previous_count and n == previous_count:
            issues.append(f"row count unchanged ({n}) — possible stale data")
        return {"n_rows": n, "issues": issues, "ok": len(issues) == 0}
