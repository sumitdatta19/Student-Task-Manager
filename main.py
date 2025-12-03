from task_manager import TaskManager

manager = TaskManager()
while True:
    print("\n=== Student Task Tracker ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("Choose an option: ")    
    if choice == "1":
        title = input("Enter task title: ")
        description = input("Enter task description: ")
        manager.add_task(title, description)
    elif choice == "2":
        manager.view_tasks()
    elif choice == "3":
        task_id = int(input("Enter task ID to update: "))
        new_title = input("Enter new title: ")
        new_description = input("Enter new description: ")
        manager.update_task(task_id, new_title, new_description)
    elif choice == "4":
        task_id = int(input("Enter task ID to delete: "))
        manager.delete_task(task_id)
    elif choice == "5":
        print("Exiting the Task Tracker. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")