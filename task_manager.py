import json
import os
from datetime import datetime

FILE_NAME = "task.json"



class Task:
    def __init__(self, task_id, title, description, priority, due_date=None):
        self.id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.due_date = due_date
        self.completed = False
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "due_date": self.due_date,
            "completed": self.completed,
            "created_at": self.created_at
        }


class User:
    def __init__(self, username):
        self.username = username
        self.tasks = []

    def generate_task_id(self):
        if not self.tasks:
            return 1
        return max(task.id for task in self.tasks) + 1

    def add_task(self, title, description, priority, due_date=None):
        task_id = self.generate_task_id()
        task = Task(task_id, title, description, priority, due_date)
        self.tasks.append(task)
        print("Task added successfully.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        for task in self.tasks:
            status = "Done" if task.completed else "Pending"
            print(f"""
ID: {task.id}
Title: {task.title}
Description: {task.description}
Priority: {task.priority}
Due Date: {task.due_date}
Status: {status}
Created At: {task.created_at}
-----------------------------
""")

    def edit_task(self, task_id, title=None, description=None, priority=None, due_date=None):
        for task in self.tasks:
            if task.id == task_id:
                task.title = title or task.title
                task.description = description or task.description
                task.priority = priority or task.priority
                task.due_date = due_date or task.due_date
                print("Task updated.")
                return
        print("Task not found.")

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                print("Task deleted.")
                return
        print("Task not found.")

    def toggle_complete(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.completed = not task.completed
                print("Task completion status changed.")
                return
        print("Task not found.")


class TaskManager:
    def __init__(self):
        self.users = {}
        self.load_data()

    def load_data(self):
        if not os.path.exists(FILE_NAME):
            return

        with open(FILE_NAME, "r") as f:
            data = json.load(f)

        for username, tasks in data.items():
            user = User(username)
            for t in tasks:
                task = Task(
                    t["id"],
                    t["title"],
                    t["description"],
                    t["priority"],
                    t["due_date"]
                )
                task.completed = t["completed"]
                task.created_at = t["created_at"]
                user.tasks.append(task)

            self.users[username] = user

    def save_data(self):
        data = {}
        for username, user in self.users.items():
            data[username] = [task.to_dict() for task in user.tasks]

        with open(FILE_NAME, "w") as f:
            json.dump(data, f, indent=4)

    def login(self):
        username = input("Enter username: ").strip()
        if username not in self.users:
            self.users[username] = User(username)
            print("New user created.")
        return self.users[username]

    def sort_tasks(self, user):
        print("1. Sort by Priority\n2. Sort by Completion Status")
        choice = input("Choose: ")

        if choice == "1":
            priority_order = {"low": 1, "medium": 2, "high": 3}
            user.tasks.sort(key=lambda t: priority_order[t.priority])
        elif choice == "2":
            user.tasks.sort(key=lambda t: t.completed)


def main():
    manager = TaskManager()
    user = manager.login()

    while True:
        print("""
1. Add Task
2. View Tasks
3. Edit Task
4. Delete Task
5. Mark Complete / Incomplete
6. Sort Tasks
7. Exit
""")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Title: ")
            desc = input("Description: ")
            priority = input("Priority (low/medium/high): ")
            due = input("Due date (YYYY-MM-DD or blank): ") or None
            user.add_task(title, desc, priority, due)
            manager.save_data()

        elif choice == "2":
            user.view_tasks()

        elif choice == "3":
            task_id = int(input("Task ID: "))
            title = input("New title (blank skip): ") or None
            desc = input("New description (blank skip): ") or None
            priority = input("New priority (blank skip): ") or None
            due = input("New due date (blank skip): ") or None
            user.edit_task(task_id, title, desc, priority, due)
            manager.save_data()

        elif choice == "4":
            user.delete_task(int(input("Task ID: ")))
            manager.save_data()

        elif choice == "5":
            user.toggle_complete(int(input("Task ID: ")))
            manager.save_data()

        elif choice == "6":
            manager.sort_tasks(user)

        elif choice == "7":
        
            print("Data saved permanently. Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
ankita