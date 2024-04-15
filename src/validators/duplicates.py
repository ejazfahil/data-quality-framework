"""Duplicate detector 2024-04-15"""
import pandas as pd
from typing import List
def check_duplicates(df:pd.DataFrame,subset:List[str]=None)->Dict:
    dups=df.duplicated(subset=subset,keep=False)
    return {"ok":not dups.any(),"duplicate_count":int(dups.sum()),
            "duplicate_pct":round(dups.mean()*100,2)}
