import pytest

from bubble_sort import bubble_sort


@pytest.mark.parametrize(
    "numbers, expected",
    [
        ([], []),
        ([5], [5]),
        ([1, 2, 3], [1, 2, 3]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
        ([-5, 3, -1, 0, 2], [-5, -1, 0, 2, 3]),
        ([3.5, -1.2, 0.0, 7.8], [-1.2, 0.0, 3.5, 7.8]),
        ([3, 1.5, -2, 4.7], [-2, 1.5, 3, 4.7]),
    ],
)
def test_bubble_sort(numbers: list[int | float], expected: list[int | float]) -> None:
    assert bubble_sort(numbers) == expected


def test_bubble_sort_does_not_modify_original_list() -> None:
    numbers = [5, 2, 4, 1]
    original = numbers.copy()

    bubble_sort(numbers)

    assert numbers == original


@pytest.mark.parametrize(
    "numbers",
    [
        "123",
        (1, 2, 3),
        None,
        [1, "2", 3],
        [1, True, 3],
        [1, 2.5, None],
    ],
)
def test_bubble_sort_invalid_input(numbers: object) -> None:
    with pytest.raises(TypeError):
        bubble_sort(numbers)  # type: ignore[arg-type]
