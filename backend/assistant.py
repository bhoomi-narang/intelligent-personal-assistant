import json
from datetime import datetime

def greet(user):
    print(f"Hello, {user.name}! How can I help you?")

def show_time(user):
    curr_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("Current time:", curr_time)

def show_help(user):
    print("""
Available Commands:
          1. hello - greetings,
          2. add note - to save the note,
          3. show notes - to show notes,
          4. delete note - to delete note,
          5. edit note - to edit a note,
          6. add task - to add the task,
          7. show tasks - to show the tasks,
          8. delete task - to delete a task,
          9. edit task - to edit a task,
          10. calculate - to perform calculations,
          11. time - to know the current time,
          12. exit - to exit the program.""")
    
def calculate(user):
    print("""
    1. Enter 1 for addition
    2. Enter 2 for Subtraction
    3. Enter 3 for Multiplication
    4. Enter 4 for Division""")
    choice = input('Enter you choice:')
    n1 = float(input("Enter first number:"))
    n2 = float(input("Enter second number:"))

    if choice == '1':
        print("Result:", n1 + n2)
    elif choice == '2':
        print("Result:", n1 - n2)
    elif choice == '3':
        print("Result:", n1*n2)
    elif choice == '4':
        if n2 != 0:
            print("Result:", n1/n2)
        else:
            print("Error: Division by zero is not allowed.")
    else:
        print("Invalid choice.")