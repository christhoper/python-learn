"""D2 测试。"""

import pytest

from week1_basics.d2_functions.exercises import (
    append_item,
    create_user,
    make_counter,
    repeat,
    sort_by_score,
    timer,
    to_query,
    total,
)


def test_append_item_no_shared_state() -> None:
    first = append_item(1)
    second = append_item(2)
    assert first == [1]
    assert second == [2]

    bucket: list = []
    assert append_item(3, bucket) is bucket
    assert bucket == [3]


def test_total() -> None:
    assert total(1, 2, 3) == 6
    assert total() == 0


def test_to_query() -> None:
    assert to_query(a=1, b="x") == "a=1&b=x"
    assert to_query() == ""


def test_create_user() -> None:
    assert create_user("hendy", age=30) == {"name": "hendy", "age": 30, "email": None}
    with pytest.raises(TypeError):
        create_user("hendy", 30)  # type: ignore[misc]


def test_make_counter() -> None:
    c1 = make_counter()
    c2 = make_counter()
    assert c1() == 1
    assert c1() == 2
    assert c2() == 1


def test_timer_keeps_metadata() -> None:
    @timer
    def add(a: int, b: int) -> int:
        return a + b

    assert add(1, 2) == 3
    assert add.__name__ == "add"


def test_repeat() -> None:
    calls: list[int] = []

    @repeat(3)
    def ping() -> str:
        calls.append(1)
        return "ok"

    assert ping() == "ok"
    assert len(calls) == 3


def test_sort_by_score() -> None:
    rows = [("b", 30), ("a", 10), ("c", 20), ("a2", 20)]
    assert sort_by_score(rows) == [("b", 30), ("a2", 20), ("c", 20), ("a", 10)]
