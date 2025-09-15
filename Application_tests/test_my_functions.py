import pytest
from mytestfunctions.MyLibs import MyFuncs

def test_add_funct():
    assert MyFuncs.add(2,2) == 4, "test add failed"