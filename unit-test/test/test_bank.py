from bank import value

def test_single():
    assert value("Hello") == "$0"
    assert value("How you doing?") == "$20"
    assert value("what's happening?") == "$100"

def test_double():
    assert value("Hello hello") == "$0"
    assert value("how you doing? how you doing?") == "$40"
    assert value("what's happening? what's happening?") == "$200"