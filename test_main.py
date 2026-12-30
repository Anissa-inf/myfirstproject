

from test import add, subtract, multiply


# Addition tests
def test_add():
    assert add(3, 5) == 8


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-2, -3) == -5


def test_add_zero():
    assert add(5, 0) == 5


# Subtraction tests
def test_subtract():
    assert subtract(5, 3) == 2


def test_subtract_negative():
    assert subtract(-2, -3) == 1


# Multiplication tests
def test_multiply():
    assert multiply(4, 3) == 12


def test_multiply_zero():
    assert multiply(5, 0) == 0
