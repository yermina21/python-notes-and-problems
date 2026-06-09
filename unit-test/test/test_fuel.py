from fuel import fuel
import pytest
def test_fuel():
    assert fuel("4/5") == "80%"
    assert fuel("5/5") == "F"
    assert fuel("0/5") == "E"
  
def test_string():
    with pytest.raises(ValueError):
         fuel("cat/5")
