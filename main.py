# main.py

import task_manager

def display_menu():
    """Displays the menu options."""
    print("\nTask Manager Menu:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

def main():
    """Main function to run the task manager."""
    while True:
        display_menu()
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            task = input("Enter the task description: ")
            task_manager.add_task(task)

        elif choice == '2':
            task_manager.view_tasks()

        elif choice == '3':
            task_manager.view_tasks()
            try:
                task_number = int(input("Enter the task number to remove: "))
                task_manager.remove_task(task_number)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '4':
            print("Exiting Task Manager. Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number between 1 and 4.")

if __name__ == "__main__":
    main()
