# Research: Phase I In-Memory Todo Application

## Decisions

### 1. Data Structure for In-Memory Store
- **Decision:** Use a Python dictionary where keys are task IDs and values are `Task` objects.
- **Rationale:** Provides O(1) lookup, update, and deletion by ID, which matches the core requirements.
- **Alternatives Considered:**
  - List of objects: O(n) for lookup/update/delete.
  - List of tuples: Less flexible than objects.

### 2. Service Layer Pattern
- **Decision:** Implement a `TodoService` class that encapsulates all CRUD logic.
- **Rationale:** Separates business logic from the CLI interface, allowing for easier testing and future migration to Phase II (API).
- **Alternatives Considered:**
  - Direct logic in CLI: Violates separation of concerns.

### 3. CLI Interaction
- **Decision:** Loop-based menu using `input()` with clear command mapping.
- **Rationale:** Simple, no external dependencies, and fulfills the Phase I console requirement.
- **Alternatives Considered:**
  - `argparse` CLI: Better for single commands, but a menu is more interactive for a todo list.

### 4. Project Structure (Single Project)
- **Decision:** Standard layout with `src/` containing `models`, `services`, and `cli`.
- **Rationale:** Clean, professional, and follows standard Python practices.
