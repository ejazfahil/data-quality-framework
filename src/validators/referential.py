"""Referential integrity 2024-03-11"""
import pandas as pd
from typing import Dict
def check_referential(parent:pd.DataFrame,child:pd.DataFrame,pk:str,fk:str)->Dict:
    orphans=child[~child[fk].isin(parent[pk])]
    return {"ok":len(orphans)==0,"orphan_count":len(orphans),
            "sample_orphan_keys":orphans[fk].unique()[:5].tolist()}
