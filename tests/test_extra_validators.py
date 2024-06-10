"""Extra validator tests 2024-06-10"""
import pytest,pandas as pd
from src.validators.referential import check_referential
from src.validators.duplicates import check_duplicates
def test_referential_ok():
    p=pd.DataFrame({"id":[1,2,3]}); c=pd.DataFrame({"fk":[1,2]})
    assert check_referential(p,c,"id","fk")["ok"]
def test_referential_fail():
    p=pd.DataFrame({"id":[1,2]}); c=pd.DataFrame({"fk":[1,99]})
    assert not check_referential(p,c,"id","fk")["ok"]
def test_no_dupes():
    assert check_duplicates(pd.DataFrame({"a":[1,2,3]}))["ok"]
def test_dupes():
    assert not check_duplicates(pd.DataFrame({"a":[1,1,2]}))["ok"]
