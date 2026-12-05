from generalfunc import *

def getsize(container, dimension):
    container.update()

    width = container.winfo_width()
    height = container.winfo_height()

    if (dimension == "height"):
        return height
    if (dimension  == "width"):
        return width
    
    return -1

def setting(root, container):
    clear(container)

    Cbutton(container, "HOME",  lambda: main_page(root, container), 10, 10)
    Cbutton(container, "SEARCH", lambda: search_pages(root, container), 110, 10)
    Cbutton(container, "LIST", lambda: list_page(root, container), 210, 10)
    Cbutton(container, "QUIT", root.destroy, 310, 10)

    ttk.Label(container, text="The setting page is steal dont cofigurate so yeah").place(x=600, y=40)

def list_page(root, container):
    clear(container)

    Cbutton(container, "HOME", lambda: main_page(root, container), 10, 10)
    Cbutton(container, "SEARCH", lambda: search_pages(root, container), 110, 10)
    Cbutton(container, "SETTING", lambda: setting(root, container), 210, 10)
    Cbutton(container, "QUIT", root.destroy,310, 10)

    ttk.Label(container, text="The list page is steal dont cofigurate so yeah").place(x=600, y=40)

def search_pages(root, container):
    height = getsize(container, "height")
    width = getsize(container, "width")

    clear(container)
    anime_name_var = StringVar()

    Cbutton(container, "HOME", lambda: main_page(root, container), 10, 10)
    Cbutton(container, "LIST", lambda:  list_page(root, container), 110, 10)
    Cbutton(container, "SETTING", lambda: setting(root, container), 210, 10)
    Cbutton(container, "QUIT", root.destroy,310, 10)

    ttk.Entry(container, textvariable=anime_name_var).place(x=10, y=60)

    result_frame = ttk.Frame(container)
    result_frame.place(x=10, y=100, width=600, height=400)
    Cbutton(container, "SEARCH", lambda: submit(anime_name_var.get(), result_frame), 200, 56)

def main_page(root, container):
    height = getsize(container, "height")
    width = getsize(container, "width")

    clear(container)
    anime_name_var = StringVar()

    Cbutton(container, "LIST", lambda: list_page(root, container), 10, 10)
    Cbutton(container, "SEARCH", lambda: search_pages(root, container), 110, 10)
    Cbutton(container, "SETTING", lambda: setting(root, container), 210, 10)
    Cbutton(container, "QUIT", root.destroy,310, 10)

    ttk.Label(container, text="The home page is steal dont cofigurate so yeah").place(x=600, y=40)