import pytest

from stack import Stack


def test_new_stack_is_empty() -> None:
    stack = Stack()

    assert len(stack) == 0
    assert not stack


def test_push_and_peek() -> None:
    stack = Stack()
    stack.push(10)

    assert stack.peek() == 10
    assert len(stack) == 1


def test_pop_returns_last_added_item() -> None:
    stack = Stack()
    stack.push(10)
    stack.push(20)
    stack.push(30)

    assert stack.pop() == 30
    assert stack.pop() == 20
    assert stack.pop() == 10


def test_pop_and_peek_on_empty_stack() -> None:
    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()

    with pytest.raises(IndexError):
        stack.peek()


def test_stack_state_after_operations() -> None:
    stack = Stack()
    stack.push("first")
    stack.push("second")

    assert len(stack) == 2
    assert stack.peek() == "second"

    stack.pop()

    assert len(stack) == 1
    assert stack.peek() == "first"
    assert bool(stack)