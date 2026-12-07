
def bubble_sort(numbers: list[int | float]) -> list[int | float]:
    """Сортирует список целых и дробных чисел по возрастанию."""

    if not isinstance(numbers, list):
        raise TypeError("Ожидается список")

    if any(type(number) not in (int, float) for number in numbers):
        raise TypeError("Список должен содержать только числа типа int или float")

    sorted_numbers = numbers.copy()

    for i in range(len(sorted_numbers) - 1):
        for j in range(len(sorted_numbers) - 1 - i):
            if sorted_numbers[j] > sorted_numbers[j + 1]:
                sorted_numbers[j], sorted_numbers[j + 1] = (
                    sorted_numbers[j + 1],
                    sorted_numbers[j],
                )

    return sorted_numbers
