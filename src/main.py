from benchmark import run_benchmark, save_results_to_csv
from bubble_sort import bubble_sort
from fibonacci import fibonacci_iterative, fibonacci_recursive
from merge_sort import merge_sort
from stack import Stack


def fibonacci_menu() -> None:
    """Обрабатывает меню вычисления чисел Фибоначчи."""

    print("\n=== Числа Фибоначчи ===")
    print("1. Итеративный способ")
    print("2. Рекурсивный способ")
    print("0. Назад")

    choice = input("Выберите способ: ")

    if choice == "0":
        return
    elif choice == "1":
        function = fibonacci_iterative
    elif choice == "2":
        function = fibonacci_recursive
    else:
        print("Некорректный выбор.")
        return

    try:
        n = int(input("Введите номер числа Фибоначчи: "))
        result = function(n)
        print(f"Результат: {result}")
    except (ValueError, TypeError) as error:
        print(f"Ошибка: {error}")


def parse_number(value: str) -> int | float:
    """Преобразует строку в целое или дробное число."""

    number = float(value)

    if number.is_integer():
        return int(number)

    return number


def sorting_menu() -> None:
    """Обрабатывает меню сортировки списков."""

    print("\n=== Сортировка ===")
    print("1. Bubble Sort")
    print("2. Merge Sort")
    print("0. Назад")

    choice = input("Выберите алгоритм: ")

    if choice == "0":
        return
    elif choice == "1":
        function = bubble_sort
    elif choice == "2":
        function = merge_sort
    else:
        print("Некорректный выбор.")
        return

    try:
        numbers = [parse_number(x) for x in input(
            "Введите числа через пробел: "
        ).split()]

        if not numbers:
            print("Список пуст.")
            return

        result = function(numbers)
        print(f"Отсортированный список: {result}")

    except ValueError:
        print("Ошибка: введите корректные числа.")


def stack_menu() -> None:
    """Обрабатывает меню работы со стеком."""

    stack = Stack()

    while True:
        print("\n=== Работа со стеком ===")
        print("1. Добавить элемент (push)")
        print("2. Удалить верхний элемент (pop)")
        print("3. Посмотреть верхний элемент (peek)")
        print("4. Узнать количество элементов")
        print("5. Проверить, пуст ли стек")
        print("0. Назад")

        choice = input("Выберите действие: ")

        if choice == "0":
            break
        elif choice == "1":
            item = input("Введите элемент: ")
            stack.push(item)
            print("Элемент добавлен.")
        elif choice == "2":
            try:
                print(f"Удалённый элемент: {stack.pop()}")
            except IndexError as error:
                print(f"Ошибка: {error}")
        elif choice == "3":
            try:
                print(f"Верхний элемент: {stack.peek()}")
            except IndexError as error:
                print(f"Ошибка: {error}")
        elif choice == "4":
            print(f"Количество элементов: {len(stack)}")
        elif choice == "5":
            print("Стек пуст." if not stack else "Стек не пуст.")
        else:
            print("Некорректный выбор.")


def benchmark_menu() -> None:
    """Запускает benchmark и сохраняет результаты."""

    print("\n=== Benchmark ===")
    print("Запуск сравнения сортировок...")

    try:
        results = run_benchmark()

        if not results:
            print("Результаты отсутствуют.")
            return

        filename = "benchmark_results.csv"
        save_results_to_csv(results, filename)

    except OSError as error:
        print(f"Ошибка при работе с файлом: {error}")
        return

    print(f"Benchmark завершён. Результаты сохранены в {filename}.")
    print(f"Количество измерений: {len(results)}")


def main() -> None:
    """Запускает главное меню приложения."""

    while True:
        print("\n=== Алгоритмический мини-пакет ===")
        print("1. Числа Фибоначчи")
        print("2. Сортировка")
        print("3. Работа со стеком")
        print("4. Benchmark")
        print("0. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "0":
            print("Завершение программы.")
            break
        elif choice == "1":
            fibonacci_menu()
        elif choice == "2":
            sorting_menu()
        elif choice == "3":
            stack_menu()
        elif choice == "4":
            benchmark_menu()
        else:
            print("Некорректный выбор. Попробуйте ещё раз.")


if __name__ == "__main__":
    main()