import tkinter as tk
from tkinter import simpledialog, messagebox

root = tk.Tk()
root.withdraw()

def calculation(first, second):
    add = first + second
    subtract = first - second 
    multiply = first * second
    if second < 1:
        division = "Cannot divide by 0"
    else:
        division = first // second
    
    result = f"""
    First + Second = {add}
    First - Second = {subtract}
    First * Second = {multiply}
    First // Second = {division}
    """

    calculationEnd = messagebox.showinfo("Result", result)

def introduce():
    while (True):
        choice = simpledialog.askinteger("How would you like to introduce yourself?", """
        [1] Name only
        [2] Name and age
        [3] Name, age and course
        [4] Return
        """)

        if choice == 1:
            name = simpledialog.askstring("Name", "What's your name?")
            messagebox.showinfo("Name", f"My name is {name}")
        elif choice == 2:
            name = simpledialog.askstring("Name", "What's your name?")
            age = simpledialog.askinteger("Age", "How old are you?")
            messagebox.showinfo("Name", f"My name is {name} and I am {age} years old")
        elif choice == 3:
            name = simpledialog.askstring("Name", "What's your name?")
            age = simpledialog.askinteger("Age", "How old are you?")
            course = simpledialog.askstring("Course", "What program are you in?")
            messagebox.showinfo("Name", f"My name is {name}. I am {age} years old and I'm from the {course} program")
        elif choice == 4:
            break 
        else:
            messagebox.showerror(None, "Bruh")
            continue 

while (True):
    toDo = simpledialog.askinteger("What would you like to do?", """
    [1] Calculate two numbers
    [2] Introduce yourself
    [3] Stop
    """)

    if toDo == 1:
        first = simpledialog.askstring("First number", "Input a number")
        second = simpledialog.askstring("Second number", "Input a number")

        first = float(first) if "." in first else int(first)
        second = float(second) if "." in second else int(second)

        calculation(first, second)
    elif toDo == 2:
        introduce()
    elif toDo == 3:
        messagebox.showinfo("Exiting", "Exiting program, kys")
        break
    else:
        messagebox.showerror(None, "Bruh")
        continue