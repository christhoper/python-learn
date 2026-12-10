"""D3 测试。"""

from dataclasses import FrozenInstanceError

import pytest

from week1_basics.d3_oop.exercises import Money, Point, Rectangle, Vector


def test_point() -> None:
    assert Point(1, 2).x == 1
    with pytest.raises(ValueError):
        Point(-1, 0)


def test_money() -> None:
    assert Money(1) < Money(2)
    assert {Money(1): "a"}[Money(1)] == "a"
    with pytest.raises(FrozenInstanceError):
        Money(1).amount = 5  # type: ignore[misc]


def test_rectangle() -> None:
    r = Rectangle(2, 3)
    assert r.area == 6

    r.width = 5
    assert r.area == 15

    with pytest.raises(ValueError):
        r.width = 0

    with pytest.raises(AttributeError):
        r.area = 10  # type: ignore[misc]


def test_vector() -> None:
    v = Vector([1, 2])
    assert v + Vector([3, 4]) == Vector([5, 6])
    assert repr(v) == "Vector([1, 2])"
    assert len(v) == 2
    assert v() == 2
    assert Vector.from_string("1,2,3") == Vector([1, 2, 3])
    assert v != Vector([1, 3])
