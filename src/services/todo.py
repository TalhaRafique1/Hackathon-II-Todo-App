from typing import List, Dict
from src.models.task import Task
from src.services.exceptions import TaskNotFoundError, ValidationError

class TodoService:
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, name: str) -> Task:
        if not name or not name.strip():
            raise ValidationError("Task name cannot be empty")

        task = Task(id=self._next_id, name=name.strip())
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        return list(self._tasks.values())

    def update_task(self, task_id: int, name: str) -> Task:
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")
        if not name or not name.strip():
            raise ValidationError("New task name cannot be empty")

        task = self._tasks[task_id]
        task.name = name.strip()
        return task

    def complete_task(self, task_id: int) -> Task:
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        task = self._tasks[task_id]
        task.is_completed = True
        return task

    def delete_task(self, task_id: int) -> bool:
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        del self._tasks[task_id]
        return True
