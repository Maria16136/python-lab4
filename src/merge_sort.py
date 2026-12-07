
def _merge(left: list[int | float], right: list[int | float]) -> list[int | float]:
    """Объединяет два отсортированных списка в один отсортированный."""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(numbers: list[int | float]) -> list[int | float]:
    """Сортирует список по возрастанию методом слияния."""

    if not isinstance(numbers, list):
        raise TypeError("Ожидается список")

    if any(type(number) not in (int, float) for number in numbers):
        raise TypeError("Список должен содержать только числа типа int или float")

    if len(numbers) <= 1:
        return numbers.copy()

    middle = len(numbers) // 2

    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])

    return _merge(left, right)