# Service Interface: Todo Service

This "contract" defines the internal service methods that the CLI will interact with.

## Methods

### `add_task(name: str) -> Task`
- **Input:** Task name.
- **Output:** The created Task object.
- **Exceptions:** ValueError if name is empty.

### `get_all_tasks() -> List[Task]`
- **Output:** List of all tasks currently in memory.

### `update_task(task_id: int, name: str) -> Task`
- **Input:** ID and new name.
- **Output:** The updated Task object.
- **Exceptions:** ValueError if name is empty or task_id not found.

### `complete_task(task_id: int) -> Task`
- **Input:** ID of the task to complete.
- **Output:** The updated Task object.
- **Exceptions:** ValueError if task_id not found.

### `delete_task(task_id: int) -> bool`
- **Input:** ID of the task to delete.
- **Output:** True if success.
- **Exceptions:** ValueError if task_id not found.
