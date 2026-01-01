class TodoError(Exception):
    """Base exception for Todo application"""
    pass

class TaskNotFoundError(TodoError):
    """Raised when a task ID does not exist"""
    pass

class ValidationError(TodoError):
    """Raised when task input is invalid"""
    pass
