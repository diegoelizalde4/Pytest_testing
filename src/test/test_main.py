import pytest
from src.main import is_greater_than,sum,login

def test_sum():
    assert sum (2,5) == 7

def test_is_greater_than():
    assert is_greater_than (10,2)



@pytest.mark.parametrize(
    "input_x,input_y,expected",
    [
        (5,1,6),
        (5, 4, 9),
        (5, 22, 27),
        (5, 151, 156),
    ]
)
def test_sum_params(input_x, input_y, expected):
    assert sum (input_x, input_y) == expected


def test_login_pass():
    login_passes = login("admin","1234")
    assert login_passes

def test_login_fail():
    login_fails = login("aaa1dmin","1231234")
    assert not login_fails