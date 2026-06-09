from twttr import shorten 

def test_twttr():
    assert shorten("ermi") == "rm"

def test_capi():
    assert shorten("ERMIAS") == "rms"
