from collections.abc import Callable

import pytest

from data_generators import (
    generate_duplicate_list,
    generate_nearly_sorted_list,
    generate_random_list,
    generate_reversed_list,
    generate_sorted_list,
)


@pytest.mark.parametrize(
    "generator",
    [
        generate_random_list,
        generate_sorted_list,
        generate_reversed_list,
        generate_nearly_sorted_list,
        generate_duplicate_list,
    ],
)
def test_generators_return_correct_size(
    generator: Callable[[int, int | None], list[int]],
) -> None:
    assert len(generator(10, seed=42)) == 10


def test_sorted_generator() -> None:
    numbers = generate_sorted_list(10, seed=42)

    assert numbers == sorted(numbers)


def test_reversed_generator() -> None:
    numbers = generate_reversed_list(10, seed=42)

    assert numbers == sorted(numbers, reverse=True)


def test_duplicate_generator() -> None:
    numbers = generate_duplicate_list(100, seed=42)

    unique_count = len(set(numbers))

    assert unique_count <= len(numbers) * 0.1


def test_nearly_sorted_generator() -> None:
    numbers = generate_nearly_sorted_list(100, seed=42)

    inversions = sum(
        numbers[i] > numbers[i + 1]
        for i in range(len(numbers) - 1)
    )

    assert inversions <= 10


@pytest.mark.parametrize(
    "generator",
    [
        generate_random_list,
        generate_sorted_list,
        generate_reversed_list,
        generate_nearly_sorted_list,
        generate_duplicate_list,
    ],
)
def test_generators_are_reproducible(
    generator: Callable[[int, int | None], list[int]],
) -> None:
    first = generator(100, seed=42)
    second = generator(100, seed=42)

    assert first == second


@pytest.mark.parametrize(
    "generator",
    [
        generate_random_list,
        generate_sorted_list,
        generate_reversed_list,
        generate_nearly_sorted_list,
        generate_duplicate_list,
    ],
)
def test_generators_reject_negative_size(
    generator: Callable[[int, int | None], list[int]],
) -> None:
    with pytest.raises(ValueError):
        generator(-1, seed=42)


@pytest.mark.parametrize(
    "generator",
    [
        generate_random_list,
        generate_sorted_list,
        generate_reversed_list,
        generate_nearly_sorted_list,
        generate_duplicate_list,
    ],
)
def test_generators_reject_invalid_size(
    generator: Callable[[int, int | None], list[int]],
) -> None:
    with pytest.raises(TypeError):
        generator(1.5, seed=42)  # type: ignore[arg-type]



