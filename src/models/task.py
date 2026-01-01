from dataclasses import dataclass

@dataclass
class Task:
    id: int
    name: str
    is_completed: bool = False

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "is_completed": self.is_completed
        }
