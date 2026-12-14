import pytest

from todo.core import add_task, complete_task, delete_task


def test_add_task_assigns_incrementing_ids():
    tasks = []
    assert add_task(tasks, "first")["id"] == 1
    assert add_task(tasks, "second")["id"] == 2


def test_add_empty_title_raises():
    with pytest.raises(ValueError):
        add_task([], "   ")


def test_complete_task():
    tasks = []
    add_task(tasks, "write code")
    assert complete_task(tasks, 1)["done"] is True


def test_delete_task():
    tasks = []
    add_task(tasks, "temp")
    delete_task(tasks, 1)
    assert tasks == []


def test_missing_task_raises():
    with pytest.raises(KeyError):
        complete_task([], 99)
