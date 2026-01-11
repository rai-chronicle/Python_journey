def main():
    tasks = []

    while True:
        print("\n======TO DO LIST======")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Delete a Task")
        print("4. Mark Task as done")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            print()
            ntask = int(input("Number of tasks to add: "))

            for i in range(ntask):
                task = input("Enter task: ")
                tasks.append({"task":task, "done":False})
                print("Task added!")

        elif choice == '2':
            print("\nTasks:")
            for index, task in enumerate(tasks):
                status = "done" if task["done"] else "not done"
                print(f"{index + +1}. {task['task']} - {status}")
            
        elif choice == '3':
            try:
                task_index = int(input("Enter the task number to delete: ")) - 1
                if 0 <= task_index < len(tasks):
                    removed_task = tasks.pop(task_index)
                    print(f"Task '{removed_task['task']}' has been removed.")
                else:
                    print(f"Task number {task_index + 1} was not found.")
            except ValueError:
                print("Invalid input! Please enter a number.")
        
        elif choice == '4':
            task_index = int(input("Enter task number to mark as done: ")) - 1
            if 0 <= task_index < len(tasks):
                tasks[task_index]["done"] = True
                print("Task marked as done!")
        
        elif choice == '5':
            print("Exiting the to do list...")
            break
        
        else:
            print("Invalid choice! Try again.")
if __name__ == "__main__":
    main()