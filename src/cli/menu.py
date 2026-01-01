import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo import TodoService
from src.services.exceptions import TodoError

class TodoCLI:
    def __init__(self):
        self.service = TodoService()

    def display_menu(self):
        print("\n--- Phase I Todo Application ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Task Complete")
        print("5. Delete Task")
        print("6. Exit")

    def run(self):
        while True:
            self.display_menu()
            choice = input("\nSelect an option: ").strip()

            try:
                if choice == '1':
                    name = input("Enter task name: ")
                    task = self.service.add_task(name)
                    print(f"Success: Added task [{task.id}]")

                elif choice == '2':
                    tasks = self.service.get_all_tasks()
                    if not tasks:
                        print("Your todo list is empty.")
                    else:
                        print("\nID  | Status    | Name")
                        print("-" * 30)
                        for t in tasks:
                            status = "[X]" if t.is_completed else "[ ]"
                            print(f"{t.id:<3} | {status:<9} | {t.name}")

                elif choice == '3':
                    tid = int(input("Enter task ID to update: "))
                    name = input("Enter new task name: ")
                    self.service.update_task(tid, name)
                    print("Success: Task updated.")

                elif choice == '4':
                    tid = int(input("Enter task ID to complete: "))
                    self.service.complete_task(tid)
                    print("Success: Task marked as complete.")

                elif choice == '5':
                    tid = int(input("Enter task ID to delete: "))
                    self.service.delete_task(tid)
                    print("Success: Task deleted.")

                elif choice == '6':
                    print("Goodbye!")
                    sys.exit(0)

                else:
                    print("Error: Invalid option.")

            except ValueError:
                print("Error: Please enter a valid number for ID.")
            except TodoError as e:
                print(f"Error: {e}")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                sys.exit(0)
