import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BG_PATH = os.path.join(BASE_DIR, "background.png")
FILE_NAME = os.path.join(BASE_DIR, "tasks.txt")

tasks = []


def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                task, status = line.strip().split("|")
                tasks.append({"task": task, "status": status})
    except FileNotFoundError:
        pass

def save_tasks():
    with open(FILE_NAME, "w") as file:
        for t in tasks:
            file.write(f"{t['task']}|{t['status']}\n")


def update_list():
    task_list.delete(0, tk.END)
    for t in tasks:
        task_list.insert(tk.END, f"{t['task']}  [{t['status']}]")
    save_tasks()

def add_task():
    task = entry.get().strip()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task")
    else:
        tasks.append({"task": task, "status": "Pending"})
        update_list()
        entry.delete(0, tk.END)

def complete_task():
    try:
        index = task_list.curselection()[0]
        tasks[index]["status"] = "Completed"
        update_list()
    except:
        messagebox.showwarning("Warning", "Select a task first")

def delete_task():
    try:
        index = task_list.curselection()[0]
        tasks.pop(index)
        update_list()
    except:
        messagebox.showwarning("Warning", "Select a task first")


root = tk.Tk()
root.title("Smart To-Do List Manager")
root.geometry("420x520")
root.resizable(False, False)


bg_image = Image.open(BG_PATH)
bg_image = bg_image.resize((420, 520))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


tk.Label(
    root,
    text="📝 Smart To-Do List",
    font=("Arial", 18, "bold"),
    bg="#ffffff"
).pack(pady=10)


entry = tk.Entry(root, font=("Arial", 12), width=28)
entry.pack(pady=8)

tk.Button(
    root,
    text="➕ Add Task",
    bg="#4CAF50",
    fg="white",
    width=18,
    command=add_task
).pack(pady=5)


frame = tk.Frame(root, bg="#ffffff")
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_list = tk.Listbox(
    frame,
    width=40,
    height=10,
    font=("Arial", 11),
    yscrollcommand=scrollbar.set
)
task_list.pack(side=tk.LEFT)
scrollbar.config(command=task_list.yview)


btn_frame = tk.Frame(root, bg="#ffffff")
btn_frame.pack(pady=10)

tk.Button(
    btn_frame,
    text="✔ Complete",
    width=16,
    bg="#2196F3",
    fg="white",
    command=complete_task
).grid(row=0, column=0, padx=5)

tk.Button(
    btn_frame,
    text="🗑 Delete",
    width=16,
    bg="#f44336",
    fg="white",
    command=delete_task
).grid(row=0, column=1, padx=5)


load_tasks()
update_list()

root.mainloop()
