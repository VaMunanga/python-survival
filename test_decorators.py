from decorators import slow_function

def test_slow_func():
    assert slow_function() == "done"
