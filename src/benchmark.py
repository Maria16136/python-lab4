import csv
import time
from collections.abc import Callable
from statistics import mean

from bubble_sort import bubble_sort
from data_generators import (
    generate_duplicate_list,
    generate_nearly_sorted_list,
    generate_random_list,
    generate_reversed_list,
    generate_sorted_list,
)
from merge_sort import merge_sort

SORT_FUNCTIONS = {
    "Bubble Sort": bubble_sort,
    "Merge Sort": merge_sort,
}

DATA_GENERATORS = {
    "Random": generate_random_list,
    "Sorted": generate_sorted_list,
    "Reversed": generate_reversed_list,
    "Nearly sorted": generate_nearly_sorted_list,
    "Duplicates": generate_duplicate_list,
}

SIZES = [100, 1000, 10000]
REPETITIONS = 5


def _measure_sorting_time(
    sort_function: Callable[[list[int | float]], list[int | float]],
    numbers: list[int | float],
) -> float:
    """Измеряет время выполнения сортировки."""

    data = numbers.copy()

    start_time = time.perf_counter()
    sort_function(data)
    end_time = time.perf_counter()

    return end_time - start_time


def run_benchmark() -> list[dict[str, str | int | float]]:
    """Проводит сравнение сортировок на разных наборах данных."""

    results = []

    for size in SIZES:
        for data_name, generator in DATA_GENERATORS.items():
            numbers = generator(size, seed=42)

            for sort_name, sort_function in SORT_FUNCTIONS.items():
                if size == 10000 and sort_name == "Bubble Sort":
                    continue

                times = []

                for _ in range(REPETITIONS):
                    elapsed_time = _measure_sorting_time(sort_function, numbers)
                    times.append(elapsed_time)

                average_time = mean(times)

                results.append({
                    "algorithm": sort_name,
                    "data_type": data_name,
                    "size": size,
                    "repetitions": REPETITIONS,
                    "average_time": average_time,
                })

    return results


def save_results_to_csv(
    results: list[dict[str, str | int | float]],
    filename: str = "benchmark_results.csv",
) -> None:
    """Сохраняет результаты benchmark в CSV-файл."""

    fieldnames = [
        "algorithm",
        "data_type",
        "size",
        "repetitions",
        "average_time",
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)
