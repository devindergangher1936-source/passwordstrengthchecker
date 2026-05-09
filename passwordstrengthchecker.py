from tkinter import *
import re

root = Tk()
root.title("Password Strength Checker")
root.geometry("500x400")

def check_password():
    password = entry.get()

    score = 0
    result = ""

    if len(password) >= 8:
        score += 1

    if re.search("[A-Z]", password):
        score += 1

    if re.search("[a-z]", password):
        score += 1

    if re.search("[0-9]", password):
        score += 1

    if re.search("[@#$%^&*!]", password):
        score += 1

    if score == 5:
        result = "Strong Password"
        label_result.config(text=result, fg="green")

    elif score >= 3:
        result = "Medium Password"
        label_result.config(text=result, fg="orange")

    else:
        result = "Weak Password"
        label_result.config(text=result, fg="red")

def show_hide():
    if entry.cget("show") == "*":
        entry.config(show="")
        btn_show.config(text="Hide Password")
    else:
        entry.config(show="*")
        btn_show.config(text="Show Password")

title = Label(root, text="Password Strength Checker", font=("Arial", 18, "bold"))
title.pack(pady=20)

label = Label(root, text="Enter Password:", font=("Arial", 12))
label.pack()

entry = Entry(root, width=30, font=("Arial", 14), show="*")
entry.pack(pady=10)

btn_show = Button(root, text="Show Password", command=show_hide)
btn_show.pack(pady=5)

btn_check = Button(root, text="Check Strength", command=check_password)
btn_check.pack(pady=10)

label_result = Label(root, text="", font=("Arial", 16, "bold"))
label_result.pack(pady=20)

root.mainloop()