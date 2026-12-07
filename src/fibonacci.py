from functools import cache


def _validate_n(n: int) -> None:
    """Проверяет корректность аргумента n."""
    if type(n) is not int:
        raise TypeError("n должно быть целым числом")

    if n < 0:
        raise ValueError("n не может быть отрицательным")


def fibonacci_iterative(n: int) -> int:
    """Вычисляет n-е число Фибоначчи итеративным способом."""
    _validate_n(n)

    if n == 0:
        return 0

    previous = 0
    current = 1

    for _ in range(2, n + 1):
        previous, current = current, previous + current

    return current


@cache
def _fibonacci_recursive(n: int) -> int:
    if n == 0:
        return 0

    if n == 1:
        return 1

    return _fibonacci_recursive(n - 1) + _fibonacci_recursive(n - 2)


def fibonacci_recursive(n: int) -> int:
    """Вычисляет n-е число Фибоначчи рекурсивным способом."""
    _validate_n(n)
    return _fibonacci_recursive(n)