from plates import is_valid

def test_check():
    assert is_valid("cs50") == True
    assert is_valid("cs50p") == False
