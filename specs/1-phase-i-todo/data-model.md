# Data Model: Phase I Todo

## Entities

### Task
Represents a single todo item in the system.

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| id | int | Unique auto-incrementing identifier | Must be unique and positive |
| name | string | The description of the task | MUST NOT be empty or only whitespace |
| is_completed | boolean | The status of the task | Default: false |

## State Transitions

- **Pending** → **Completed**: When marked as complete.
- **Completed** → **Pending**: (Optional) if unmarking is allowed, but primary requirement is P1 complete.
- **Any** → **Deleted**: When removed from the system.
