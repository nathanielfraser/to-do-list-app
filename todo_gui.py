# Advanced To-Do List App (GUI)
# Created by Nathaniel Fraser-Solomon

import tkinter as tk
from tkinter import messagebox
import os

FILENAME = "tasks.txt"


# ---------- File Handling ----------
def load_tasks():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as file:
        return [line.strip() for line in file.readlines()]


def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


# ---------- Theme Handling ----------
is_dark_mode = False

def toggle_theme():
    global is_dark_mode
    is_dark_mode = not is_dark_mode
    apply_theme()


def apply_theme():
    if is_dark_mode:
        bg_color = "#1e1e1e"
        fg_color = "#f5f5f5"
        button_bg = "#3a3a3a"
        highlight = "#5cb85c"
    else:
        bg_color = "#f0f0f0"
        fg_color = "#000000"
        button_bg = "#ffffff"
        highlight = "#0275d8"

    window.config(bg=bg_color)
    label_title.config(bg=bg_color, fg=fg_color)
    frame_buttons.config(bg=bg_color)
    listbox_tasks.config(bg=button_bg, fg=fg_color, selectbackground=highlight)
    entry_task.config(bg="#ffffff" if not is_dark_mode else "#2d2d2d", fg=fg_color, insertbackground=fg_color)

    for btn in [btn_add, btn_delete, btn_done, btn_theme]:
        btn.config(bg=highlight if btn == btn_theme else button_bg, fg=fg_color, activebackground=highlight)


# ---------- Task Logic ----------
def add_task():
    task = entry_task.get().strip()
    if task:
        listbox_tasks.insert(tk.END, f"[ ] {task}")
        entry_task.delete(0, tk.END)
        save_tasks(listbox_tasks.get(0, tk.END))
    else:
        messagebox.showwarning("Input Error", "Task cannot be empty.")


def delete_task():
    try:
        index = listbox_tasks.curselection()[0]
        listbox_tasks.delete(index)
        save_tasks(listbox_tasks.get(0, tk.END))
    except IndexError:
        messagebox.showwarning("Selection Error", "No task selected.")


def mark_done():
    try:
        index = listbox_tasks.curselection()[0]
        task = listbox_tasks.get(index)
        if task.startswith("[ ]"):
            task = task.replace("[ ]", "[x]")
        elif task.startswith("[x]"):
            task = task.replace("[x]", "[ ]")
        listbox_tasks.delete(index)
        listbox_tasks.insert(index, task)
        save_tasks(listbox_tasks.get(0, tk.END))
    except IndexError:
        messagebox.showwarning("Selection Error", "No task selected.")


# ---------- Window Setup ----------
window = tk.Tk()
window.title("To-Do List App")
window.geometry("420x480")
window.resizable(False, False)

label_title = tk.Label(window, text="My To-Do List", font=("Helvetica", 18, "bold"))
label_title.pack(pady=10)

listbox_tasks = tk.Listbox(
    window,
    width=50,
    height=15,
    selectbackground="#0275d8",
    font=("Helvetica", 12),
    borderwidth=0,
    highlightthickness=0
)
listbox_tasks.pack(pady=10)

scrollbar = tk.Scrollbar(window)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox_tasks.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox_tasks.yview)

entry_task = tk.Entry(window, width=40, font=("Helvetica", 12))
entry_task.pack(pady=10)

frame_buttons = tk.Frame(window)
frame_buttons.pack(pady=10)

btn_add = tk.Button(frame_buttons, text="Add Task", width=10, command=add_task)
btn_add.grid(row=0, column=0, padx=5)

btn_delete = tk.Button(frame_buttons, text="Delete", width=10, command=delete_task)
btn_delete.grid(row=0, column=1, padx=5)

btn_done = tk.Button(frame_buttons, text="Mark Done", width=10, command=mark_done)
btn_done.grid(row=0, column=2, padx=5)

btn_theme = tk.Button(window, text="Toggle Theme", width=15, command=toggle_theme)
btn_theme.pack(pady=10)

for task in load_tasks():
    listbox_tasks.insert(tk.END, task)

apply_theme()
window.mainloop()
