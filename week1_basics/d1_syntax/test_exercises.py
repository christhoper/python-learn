"""D1 测试。做完一题跑一次 make d1。"""

from week1_basics.d1_syntax.exercises import (
    common,
    count_words,
    even_squares,
    flatten,
    format_score,
    last_two,
    min_max,
    numbered,
    reverse_text,
    to_grades,
    zip_to_dict,
)


def test_last_two() -> None:
    assert last_two([1, 2, 3, 4]) == [3, 4]
    assert last_two([1]) == [1]


def test_reverse_text() -> None:
    assert reverse_text("abc") == "cba"
    assert reverse_text("") == ""


def test_even_squares() -> None:
    assert even_squares([1, 2, 3, 4]) == [4, 16]
    assert even_squares([]) == []


def test_to_grades() -> None:
    assert to_grades([("a", 90), ("b", 59), ("c", 60)]) == {
        "a": "pass",
        "b": "fail",
        "c": "pass",
    }


def test_numbered() -> None:
    assert numbered(["apple", "banana"]) == ["1. apple", "2. banana"]


def test_zip_to_dict() -> None:
    assert zip_to_dict(["a", "b"], [1, 2]) == {"a": 1, "b": 2}
    assert zip_to_dict(["a", "b", "c"], [1, 2]) == {"a": 1, "b": 2}


def test_common() -> None:
    assert common([3, 1, 2], [2, 3, 4]) == [2, 3]


def test_min_max() -> None:
    assert min_max([3, 1, 2]) == (1, 3)


def test_format_score() -> None:
    assert format_score("hendy", 90) == "hendy: 90.0 (A)"
    assert format_score("hendy", 85) == "hendy: 85.0 (B)"
    assert format_score("hendy", 60) == "hendy: 60.0 (C)"
    assert format_score("hendy", 59) == "hendy: 59.0 (D)"


def test_flatten() -> None:
    assert flatten([[1, 2], [3], []]) == [1, 2, 3]


def test_count_words() -> None:
    assert count_words("Hello, hello world!") == {"hello": 2, "world": 1}
    assert count_words("") == {}
