import tkinter as tk
from tkinter.filedialog import askopenfilename, asksaveasfilename


def undo(text_edit):
    try:
        text_edit.edit_undo()
    except tk.TclError:
        pass

def redo(text_edit):
    try:
        text_edit.edit_redo()
    except tk.TclError:
        pass
