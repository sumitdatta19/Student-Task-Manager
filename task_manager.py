import json
from task import Task
from datetime import datetime

class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = self.load_from_file()

    def load_from_file(self):
        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_to_file(self):
        with open(self.filename, "w") as file:
            json.dump(self.tasks, file, indent=4)

    def add_task(self, title, description):
        if self.tasks:
            last_id = max(task["id"] for task in self.tasks)
            task_id = last_id + 1
        else:
            task_id = 1

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        task = Task(title, description, created_at)
        task_dict = task.__dict__
        task_dict["id"] = task_id

        self.tasks.append(task_dict)
        self.save_to_file()
        print(f"Task added with ID: {task_id}")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return
        for t in self.tasks:
            print(f"ID: {t['id']} | {t['title']} - {t['description']} - {t['created_at']}")

    def update_task(self, task_id, new_title, new_description):
        found = False
        for task in self.tasks:
            if task["id"] == task_id:
                task["title"] = new_title
                task["description"] = new_description
                self.save_to_file()
                print(f"Task with ID {task_id} updated successfully!")
                found = True
                break
        if not found:
            print("Task with this ID not found!")

    def delete_task(self, task_id):
        found = False
        for task in self.tasks:
            if task["id"] == task_id:
                self.tasks.remove(task)
                found = True
                break
        if found:
            self.save_to_file()
            print(f"Task with ID {task_id} deleted successfully!")
        else:
            print("Task with this ID not found!")
