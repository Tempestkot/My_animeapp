from tkinter import *
from tkinter import ttk

from request import *

def clear(container):
    for widget in container.winfo_children():
        widget.destroy()

def Cbutton(_master, text, command, x, y):
    ttk.Button(_master, text=text, command=command, style="Red.TButton").place(x=x, y=y)

def submit(name, result_frame):
    clear(result_frame)
    name = name.strip()

    if not name:
        ttk.Label(result_frame, text="Type an anime name first").place(x=0, y=0)
        return

    anime = search_anime(name)
    if not anime:
        ttk.Label(result_frame, text="Anime not found").place(x=0, y=0)
        return

    titles = anime.get("title") or {}
    title = titles.get("english") or titles.get("romaji") or "Unknown title"

    cover_url = (anime.get("coverImage") or {}).get("large")
    if cover_url:
        photo = load_image(cover_url)
        label = ttk.Label(result_frame, image=photo)
        label.image = photo
        label.place(x=0, y=0)

    ttk.Label(result_frame, text=title).place(x=0, y=300)