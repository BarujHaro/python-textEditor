import tkinter as tk
from tkinter.filedialog import askopenfilename, asksaveasfilename


def find_text(window, text_edit):
    find_window = tk.Toplevel(window)
    find_window.title("Find text")
    find_window.transient(window)  
    find_window.resizable(False, False)

    tk.Label(find_window, text="Find:").grid(row=0, column=0, padx=5, pady=5)
    entry = tk.Entry(find_window, width=30)
    entry.grid(row=0, column=1, padx=5, pady=5)

    def search():
        text_edit.tag_remove("highlight", "1.0", tk.END)   
        search_text = entry.get()
        if search_text:
            start_pos = "1.0"
            while True:
                start_pos = text_edit.search(search_text, start_pos, stopindex=tk.END, nocase=True)
                if not start_pos:
                    break
                end_pos = f"{start_pos}+{len(search_text)}c"
                text_edit.tag_add("highlight", start_pos, end_pos)
                start_pos = end_pos
            text_edit.tag_config("highlight", background="yellow", foreground="black")

    tk.Button(find_window, text="Find", command=search).grid(row=0, column=2, padx=5, pady=5)

def replace_text(window, text_edit):
    replace_window = tk.Toplevel(window)
    replace_window.title("Find and Replace")
    replace_window.transient(window)
    replace_window.resizable(False, False)

    tk.Label(replace_window, text="Find:").grid(row=0, column=0, padx=5, pady=5)
    find_entry = tk.Entry(replace_window, width=30)
    find_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(replace_window, text="Replace with:").grid(row=1, column=0, padx=5, pady=5)
    replace_entry = tk.Entry(replace_window, width=30)
    replace_entry.grid(row=1, column=1, padx=5, pady=5)

    def replace_all():
        find_text = find_entry.get()
        replace_text = replace_entry.get()

        if find_text:
            content = text_edit.get("1.0", tk.END)
            new_content = content.replace(find_text, replace_text)
            text_edit.delete("1.0", tk.END)
            text_edit.insert("1.0", new_content)

    tk.Button(replace_window, text="Replace all", command=replace_all).grid(row=2, column=0, columnspan=2, pady=10)

