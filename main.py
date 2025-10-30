import tkinter as tk

import components.search
import components.ReUndo
import components.OpenSaveFile
import components.CoCuPa


def main():
    window = tk.Tk()
    window.title("Text Editor")
    window.rowconfigure(0, minsize=400)
    window.columnconfigure(1, minsize=400)

    text_frame = tk.Frame(window)
    text_frame.grid(row=0, column=1, sticky="nsew")
    text_frame.rowconfigure(0, weight=1)
    text_frame.columnconfigure(0, weight=1)

    text_edit = tk.Text(text_frame, font="Helvetica 18", undo=True, wrap=tk.WORD)
    text_edit.grid(row=0, column=0, sticky="nsew")

    scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_edit.yview)
    scrollbar.grid(row=0, column=1, sticky="ns")
    text_edit.config(yscrollcommand=scrollbar.set)


    frame = tk.Frame(window, relief=tk.RAISED, bd=2)

    save_button = tk.Button(frame, text="Save", command=lambda: components.OpenSaveFile.save_file(window, text_edit))
    open_button = tk.Button(frame, text="Open", command=lambda: components.OpenSaveFile.open_file(window, text_edit))
    find_button = tk.Button(frame, text="Find", command=lambda: components.search.find_text(window, text_edit))
    replace_button = tk.Button(frame, text="Replace", command=lambda: components.search.replace_text(window, text_edit))
    undo_button = tk.Button(frame, text="Undo", command=lambda: components.ReUndo.undo(text_edit))
    redo_button = tk.Button(frame, text="Redo", command=lambda: components.ReUndo.redo(text_edit))
    copy_button = tk.Button(frame, text="Copy", command=lambda: components.CoCuPa.copy(text_edit))
    cut_button = tk.Button(frame, text="Cut", command=lambda: components.CoCuPa.cut(text_edit))
    paste_button = tk.Button(frame, text="Paste", command=lambda: components.CoCuPa.paste(text_edit))
    select_all_button = tk.Button(frame, text="Select all", command=lambda: components.CoCuPa.select_all(text_edit))

    save_button.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
    open_button.grid(row=1, column=0, padx=5, sticky="ew")
    undo_button.grid(row=2, column=0, padx=5, pady=5, sticky="ew")
    redo_button.grid(row=3, column=0, padx=5, pady=5, sticky="ew")
    copy_button.grid(row=4, column=0, padx=5, pady=5, sticky="ew")
    cut_button.grid(row=5, column=0, padx=5, pady=5, sticky="ew")
    paste_button.grid(row=6, column=0, padx=5, pady=5, sticky="ew")
    select_all_button.grid(row=7, column=0, padx=5, pady=5, sticky="ew")
    find_button.grid(row=8, column=0, padx=5, pady=5, sticky="ew")
    replace_button.grid(row=9, column=0, padx=5, pady=5, sticky="ew")
    
    
    frame.grid(row=0, column=0, sticky="ns")


    window.bind("<Control-s>", lambda x: components.OpenSaveFile.save_file(window, text_edit))
    window.bind("<Control-o>", lambda x: components.OpenSaveFile.open_file(window, text_edit))
    window.bind("<Control-z>", lambda e: components.ReUndo.undo(text_edit))
    window.bind("<Control-y>", lambda e: components.ReUndo.redo(text_edit))
    window.bind("<Control-c>", lambda e: components.CoCuPa.copy(text_edit))
    window.bind("<Control-x>", lambda e: components.CoCuPa.cut(text_edit))
    window.bind("<Control-v>", lambda e: components.CoCuPa.paste(text_edit))
    window.bind("<Control-a>", lambda e: components.CoCuPa.select_all(text_edit))
    
    
    window.mainloop()


if __name__ == "__main__":
    main()
