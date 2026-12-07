import csv

import pytest

import benchmark
from benchmark import _measure_sorting_time
from bubble_sort import bubble_sort
from merge_sort import merge_sort


@pytest.mark.parametrize("sort_function", [bubble_sort, merge_sort])
def test_measure_sorting_time(sort_function):
    numbers = [5, 2, 8, 1, 3]

    elapsed_time = _measure_sorting_time(sort_function, numbers)

    assert elapsed_time > 0
    assert numbers == [5, 2, 8, 1, 3]


def test_run_benchmark(monkeypatch):
    monkeypatch.setattr(benchmark, "SIZES", [5])
    monkeypatch.setattr(benchmark, "REPETITIONS", 2)

    results = benchmark.run_benchmark()

    assert len(results) == 10

    for result in results:
        assert result["size"] == 5
        assert result["repetitions"] == 2
        assert result["algorithm"] in ["Bubble Sort", "Merge Sort"]
        assert result["data_type"] in benchmark.DATA_GENERATORS
        assert result["average_time"] >= 0


def test_save_results_to_csv(tmp_path):
    results = [
        {
            "algorithm": "Merge Sort",
            "data_type": "Random",
            "size": 100,
            "repetitions": 5,
            "average_time": 0.001,
        }
    ]

    filename = tmp_path / "results.csv"

    benchmark.save_results_to_csv(results, filename)

    with open(filename, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert len(rows) == 1
    assert rows[0]["algorithm"] == "Merge Sort"
    assert rows[0]["data_type"] == "Random"
    assert rows[0]["size"] == "100"
    assert rows[0]["repetitions"] == "5"

