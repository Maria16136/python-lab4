import random


def _validate_size(size: int) -> None:
    """Проверяет корректность размера генерируемого списка."""

    if type(size) is not int:
        raise TypeError("Размер должен быть целым числом")

    if size < 0:
        raise ValueError("Размер не может быть отрицательным")

def generate_random_list(size: int, seed: int | None = None) -> list[int]:
    """Создаёт список случайных целых чисел."""

    _validate_size(size)

    rng = random.Random(seed)

    return [rng.randint(0, 1000) for _ in range(size)]


def generate_sorted_list(size: int, seed: int | None = None) -> list[int]:
    """Создаёт отсортированный список случайных целых чисел."""

    _validate_size(size)

    rng = random.Random(seed)
    numbers = [rng.randint(0, 1000) for _ in range(size)]

    return sorted(numbers)


def generate_reversed_list(size: int, seed: int | None = None) -> list[int]:
    """Создаёт список случайных целых чисел, отсортированный по убыванию."""

    _validate_size(size)

    rng = random.Random(seed)
    numbers = [rng.randint(0, 1000) for _ in range(size)]

    return sorted(numbers, reverse=True)


def generate_nearly_sorted_list(size: int, seed: int | None = None) -> list[int]:
    """Создаёт почти отсортированный список случайных целых чисел."""

    _validate_size(size)

    rng = random.Random(seed)
    numbers = sorted(rng.randint(0, 1000) for _ in range(size))

    for _ in range(size // 10):

        index = rng.randint(0, size - 2)
        numbers[index], numbers[index + 1] = numbers[index + 1], numbers[index]

    return numbers


def generate_duplicate_list(size: int, seed: int | None = None) -> list[int]:
    """Создаёт список с большим количеством повторяющихся значений."""

    _validate_size(size)

    rng = random.Random(seed)

    return [rng.randint(0, 5) for _ in range(size)]






