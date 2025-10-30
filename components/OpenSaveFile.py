import tkinter as tk
from tkinter.filedialog import askopenfilename, asksaveasfilename


current_file = None 

def open_file(window, text_edit):
    global current_file
    filepath = askopenfilename(filetypes=[("Text Files", "*.txt")])
    if not filepath:
        return

    text_edit.delete(1.0,tk.END)
    with open(filepath, "r") as f:
        content = f.read()
        text_edit.insert(tk.END, content)
    current_file = filepath
    window.title(f"Open File: {filepath}")

def save_as_file(window, text_edit):
    global current_file
    filepath = asksaveasfilename(filetypes=[("Text Files", "*.txt")])
    if not filepath:
        return
    with open(filepath, "w") as f:
        content = text_edit.get(1.0, tk.END)
        f.write(content)
    current_file = filepath
    window.title(f"Open File: {filepath}")

def save_file(window, text_edit):
    global current_file
    if current_file is None:
        
        save_as_file(window, text_edit)
        return

    with open(current_file, "w") as f:
        f.write(text_edit.get(1.0, tk.END))

    window.title(f"Text Editor - {current_file}")
