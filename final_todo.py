def main():
    task_list = []

    print("Task Manager")
    print("Choose (a/b/c/d/e/f):\n"
          "a. Add new task\n"
          "b. View task list\n"
          "c. Delete task\n"
          "d. Clear list\n"
          "e. Edit task\n"
          "f. Exit")

    while True:
        choice = input("\nYour choice: ").lower()

        if choice == "a":
            title = input("Enter task title:\n")
            task_list.append(title)
            print("Task added.")
        
        elif choice == "b":
            if not task_list:
                print("No tasks found.")
            else:
                for idx, task in enumerate(task_list, 1):
                    print(f"{idx}. {task}")
        
        elif choice == "c":
            if not task_list:
                print("List is empty.")
            else:
                try:
                    i = int(input("Enter task number to delete:\n"))
                    removed = task_list.pop(i - 1)
                    print(f"Removed: {removed}")
                except (ValueError, IndexError):
                    print("Invalid task number.")
        
        elif choice == "d":
            task_list.clear()
            print("All tasks cleared.")
        
        elif choice == "e":
            if not task_list:
                print("No tasks to edit.")
            else:
                try:
                    i = int(input("Enter task number to edit:\n"))
                    new_title = input("Enter new task title:\n")
                    task_list[i - 1] = new_title
                    print("Task updated.")
                except (ValueError, IndexError):
                    print("Invalid task number.")
        
        elif choice == "f":
            print("Exiting. Goodbye!")
            break
        
        else:
            print("Invalid option. Use [a/b/c/d/e/f].")
main()