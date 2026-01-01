from src.services.todo import TodoService
import pytest

def test_add_task():
    service = TodoService()
    task = service.add_task('Test')
    assert task.id == 1
    assert task.name == 'Test'
    assert len(service.get_all_tasks()) == 1

def test_complete_task():
    service = TodoService()
    task = service.add_task('Test')
    service.complete_task(task.id)
    assert service.get_all_tasks()[0].is_completed == True