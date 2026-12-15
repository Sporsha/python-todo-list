import json
import os

FILE_NAME = "tasks.txt"


class Task:
    def __init__(self, name, completed=False):
        self.name = name
        self.completed = completed


class TodoList:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    # Add a task
    def add_task(self, name):
        if name.strip() == "":
            print("Task cannot be empty.")
            return

        task = Task(name)
        self.tasks.append(task)
        self.save_tasks()
        print("Task added successfully!")

    # View all tasks
    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        else:
            for i, task in enumerate(self.tasks):
                status = "Completed" if task.completed else "Not completed"
                print(f"{i + 1}. {task.name} - {status}")

    # Mark a task as completed
    def mark_task_completed(self):
        if not self.tasks:
            print("No tasks available.")
            return

        self.view_tasks()

        try:
            number = int(input("Enter task number: "))

            if 1 <= number <= len(self.tasks):
                self.tasks[number - 1].completed = True
                self.save_tasks()
                print("Task marked as completed!")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Please enter a valid number.")

    # Delete a task
    def delete_task(self):
        if not self.tasks:
            print("No tasks available.")
            return

        self.view_tasks()

        try:
            number = int(input("Enter task number to delete: "))

            if 1 <= number <= len(self.tasks):
                deleted = self.tasks.pop(number - 1)
                self.save_tasks()
                print(f"Deleted: {deleted.name}")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Please enter a valid number.")

    # Save tasks to JSON file
    def save_tasks(self):
        data = []

        for task in self.tasks:
            data.append({
                "name": task.name,
                "completed": task.completed
            })

        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

    # Load saved tasks
    def load_tasks(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

            for item in data:
                task = Task(item["name"], item["completed"])
                self.tasks.append(task)


# Main application menu
def main():
    todo = TodoList()

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark task as completed")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter your task: ")
            todo.add_task(name)

        elif choice == "2":
            todo.view_tasks()

        elif choice == "3":
            todo.mark_task_completed()

        elif choice == "4":
            todo.delete_task()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()