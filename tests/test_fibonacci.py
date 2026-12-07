import pytest

from fibonacci import fibonacci_iterative, fibonacci_recursive

FIBONACCI_TEST_CASES = [
    (0, 0),
    (1, 1),
    (2, 1),
    (3, 2),
    (4, 3),
    (5, 5),
    (10, 55),
    (15, 610),
]


@pytest.mark.parametrize("n, expected", FIBONACCI_TEST_CASES)
def test_fibonacci_iterative(n: int, expected: int) -> None:
    assert fibonacci_iterative(n) == expected


@pytest.mark.parametrize("n, expected", FIBONACCI_TEST_CASES)
def test_fibonacci_recursive(n: int, expected: int) -> None:
    assert fibonacci_recursive(n) == expected


@pytest.mark.parametrize("n", [-1, -5])
def test_fibonacci_negative_number(n: int) -> None:
    with pytest.raises(ValueError):
        fibonacci_iterative(n)

    with pytest.raises(ValueError):
        fibonacci_recursive(n)


@pytest.mark.parametrize("n", [1.5, "5", None, True])
def test_fibonacci_invalid_type(n: object) -> None:
    with pytest.raises(TypeError):
        fibonacci_iterative(n)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        fibonacci_recursive(n)  # type: ignore[arg-type]