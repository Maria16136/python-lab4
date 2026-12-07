class Stack:
    """Реализует структуру данных стек."""

    def __init__(self) -> None:
        self._items = []

    def push(self, item: object) -> None:
        """Добавляет элемент на вершину стека."""
        self._items.append(item)

    def pop(self) -> object:
        """Удаляет и возвращает верхний элемент стека."""

        if not self._items:
            raise IndexError("Стек пуст")

        return self._items.pop()

    def peek(self) -> object:
        """Возвращает верхний элемент стека без удаления."""

        if not self._items:
            raise IndexError("Стек пуст")

        return self._items[-1]

    def __len__(self) -> int:
        """Возвращает количество элементов в стеке."""
        return len(self._items)

    def __bool__(self) -> bool:
        """Проверяет, содержит ли стек элементы."""
        return bool(self._items)