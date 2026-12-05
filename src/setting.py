def setting(root, container):
    clear(container)

    Cbutton(container, "HOME",  lambda: main_page(root, container), 1, 0)
    Cbutton(container, "LIST", lambda: list_page(root, container), 1, 1)
    Cbutton(container, "QUIT", root.destroy, 1, 3)