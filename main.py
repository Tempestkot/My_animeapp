from tkinter import *
from tkinter import ttk

def clear(container):
    for widget in container.winfo_children():
        widget.destroy()

def Cbutton(_master, text, command, column, row):
    ttk.Button(_master, text=text, command=command).grid(column=column, row=row)

def setting(root, container):
    clear(container)

    Cbutton(container, "HOME",  lambda: main_page(root, container), 1, 0)
    Cbutton(container, "LIST", lambda: list_page(root, container), 1, 1)
    Cbutton(container, "QUIT", root.destroy, 1, 3)

def list_page(root, container):
    clear(container)

    Cbutton(container, "HOME",  lambda: main_page(root, container), 1, 0)
    Cbutton(container, "SETTING", lambda: setting(root, container), 1, 1)
    Cbutton(container, "QUIT", root.destroy, 1, 3)

def main_page(root, container):
    clear(container)

    Cbutton(container, "LIST", lambda: list_page(root, container), 1, 0)
    Cbutton(container, "SETTING", lambda: setting(root, container), 1, 1)
    Cbutton(container, "QUIT", root.destroy, 1, 3)

def main():
    root = Tk()
    root.title("My_animeapp")

    container = ttk.Frame(root, padding=5)
    container.grid()

    main_page(root, container)
    root.mainloop()

if __name__ == "__main__":
    main()