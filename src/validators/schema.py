"""Schema validator 2024-01-15"""
import pandas as pd
from dataclasses import dataclass, field
from typing import Dict, Any, List

@dataclass
class ColumnSpec:
    dtype: str
    nullable: bool = True
    min_val: Any = None
    max_val: Any = None
    allowed: List[Any] = field(default_factory=list)

class SchemaValidator:
    def __init__(self, spec: Dict[str, ColumnSpec]):
        self.spec = spec

    def validate(self, df: pd.DataFrame) -> Dict[str, List[str]]:
        errors: Dict[str, List[str]] = {}
        for col, s in self.spec.items():
            errs = []
            if col not in df.columns:
                errs.append("missing column")
                errors[col] = errs; continue
            if not s.nullable and df[col].isnull().any():
                errs.append(f"nulls found: {df[col].isnull().sum()}")
            if s.min_val is not None and (df[col].dropna() < s.min_val).any():
                errs.append(f"values below min {s.min_val}")
            if s.max_val is not None and (df[col].dropna() > s.max_val).any():
                errs.append(f"values above max {s.max_val}")
            if s.allowed and not df[col].dropna().isin(s.allowed).all():
                bad = df[col][~df[col].isin(s.allowed)].unique()[:5].tolist()
                errs.append(f"unexpected values: {bad}")
            if errs: errors[col] = errs
        return errors
