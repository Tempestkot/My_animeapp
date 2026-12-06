from tkinter import *
from tkinter import ttk

from pages import *
from request import *
from generalfunc import *

def main():
    root = Tk()
    root.title("My_animeapp")
    root.geometry("1000x900")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Red.TButton", background="red", foreground="white")
    style.map("Red.TButton", background=[("active", "darkred")])

    container = ttk.Frame(root)
    container.place(x=0, y=0, relwidth=1, relheight=1)

    main_page(root, container)
    root.update()
    root.mainloop()

if __name__ == "__main__":
    main()