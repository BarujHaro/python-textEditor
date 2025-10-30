import tkinter as tk



def copy(text_widget):
    try:
        selected_text = text_widget.get(tk.SEL_FIRST, tk.SEL_LAST)
        text_widget.clipboard_clear()
        text_widget.clipboard_append(selected_text)
    except tk.TclError:

        pass    



def cut(text_widget):
    try:
       
        selected_text = text_widget.get(tk.SEL_FIRST, tk.SEL_LAST)
        text_widget.clipboard_clear()
        text_widget.clipboard_append(selected_text)
        text_widget.delete(tk.SEL_FIRST, tk.SEL_LAST)
    except tk.TclError:
        
        pass




def paste(text_widget):
    try:
        clipboard_text = text_widget.clipboard_get()
        text_widget.insert(tk.INSERT, clipboard_text)
    except tk.TclError: 
        pass


def select_all(text_widget):
    text_widget.tag_add(tk.SEL, "1.0", tk.END)
    text_widget.mark_set(tk.INSERT, "1.0")
    text_widget.see(tk.INSERT)