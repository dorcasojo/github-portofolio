import pytest
from jar import Jar


def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0


def test_deposit():
    jar = Jar()
    jar.deposit(5)
    assert jar.size == 5


def test_deposit_too_many():
    jar = Jar(capacity=4)
    with pytest.raises(ValueError):
        jar.deposit(5)
    assert jar.size == 0


def test_withdraw():
    jar = Jar()
    jar.deposit(5)
    jar.withdraw(2)
    assert jar.size == 3


def test_withdraw_too_many():
    jar = Jar()
    jar.deposit(1)
    with pytest.raises(ValueError):
        jar.withdraw(2)
    assert jar.size == 1


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(2)
    assert str(jar) == "🍪🍪"
