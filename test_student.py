from models import Student
import pytest

    
def test_trust_score():
    assert Student(phone_number = "+26378655499", name = "Takudzwa", programme = "CS", email = "munangatakudzwa@gmail.com", campus_residence = "Off Campus").trust_score == 0

def test_deduct_40():
    jimbo: Student = Student(phone_number = "+26378655499", name = "Takudzwa", programme = "CS", email = "munangatakudzwa@gmail.com", campus_residence = "Off Campus")
    jimbo.deduct_trust_points(40)
    assert jimbo.trust_score() == 60

def test_clamp_zero():
    jim: Student = Student(phone_number = "+26378658499", name = "Takudzwa", programme = "CS", email = "munanga@gmail.com", campus_residence = "Off Campus")
    jim.deduct_trust_points(70) # so that we start with 30
    jim.deduct_trust_points(50)
    assert jim.trust_score() == 0

def test_increase_within_bounds():
        tim: Student = Student(phone_number = "+26378658479", name = "Tim", programme = "CS", email = "tim@gmail.com", campus_residence = "Off Campus")
        tim.deduct_trust_points(10) # so that we start with 90
        tim.increase_trust_points(20)
        assert tim.trust_score() == 100

def test_increase_within_bounds_2():
    kim: Student = Student(phone_number = "+26378158479", name = "Kim", programme = "CS", email = "kim@gmail.com", campus_residence = "Off Campus")
    kim.deduct_trust_points(20) # so that we start with 80
    kim.increase_trust_points(30)
    assert kim.trust_score() == 100


def test_negative_points():
    with pytest.raises(ValueError):
        assert Student().increase_trust_points(-10)

def test_phone_number_immutability():
     jack : Student = Student(phone_number ="new", name = "jack", programme = "CS", email = "jack@gmail.com", campus_residence = "Off Campus")
     with pytest.raises(AttributeError):
          assert jack.phone_number("new")

