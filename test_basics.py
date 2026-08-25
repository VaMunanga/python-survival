import pytest
from basics import Person, greet, add_numbers, average, safe_divide


def test_greet():
    assert greet("Alice") == "Hello Alice"

def test_add_numbers():
    assert add_numbers(2, 3) == 5

def test_average():
    assert average([1.0,2.0,3.0]) == 2.0

def test_safe_divide_null():
    assert safe_divide(10.0,0.0) is None

def test_person_adult_true():
    assert Person("Alice",20).is_adult() == True

def test_person_adult_false():
    assert Person("Bob",16).is_adult() == False

def test_safe_divide():
    assert safe_divide(10.0,2.0) == 5

def test_average_null():
    with pytest.raises(ValueError):
        assert average([])
