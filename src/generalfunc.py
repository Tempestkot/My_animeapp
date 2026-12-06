from tkinter import *
from tkinter import ttk
from request import *

def clear(parent):
    for widget in parent.winfo_children():
        widget.destroy()

def Cbutton(parent, text, command, x, y):
    ttk.Button(parent, text=text, command=command, style="Red.TButton").place(x=x, y=y)

def getsize(container, dimension):
    container.update()

    width = container.winfo_width()
    height = container.winfo_height()

    if (dimension == "height"):
        return height
    if (dimension  == "width"):
        return width
    
    return -1

def show_description(parent, text):
    label = ttk.Label(parent, text="DESCRIPTION:", justify="left").place(x=220 , y=150)
    label = ttk.Label(parent, text=text, wraplength=300, justify="left")
    label.place(x=320, y=150)

    def on_resize(event):
        label.config(wraplength=event.width / 1.5)

    parent.bind("<Configure>", on_resize)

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
    score = anime.get("averageScore")
    genres = anime.get("genres")
    tags = anime.get("tags")
    episodes = anime.get("episodes")
    status = anime.get("status")
    description = anime.get("description")

    cover_url = (anime.get("coverImage") or {}).get("large")
    if cover_url:
        photo = load_image(cover_url)
        label = ttk.Label(result_frame, image=photo)
        label.image = photo
        label.place(x=0, y=0)

    ttk.Label(result_frame, text="TITLE:").place(x=220, y=50)
    ttk.Label(result_frame, text=title).place(x=260, y=50)

    ttk.Label(result_frame, text="SCORE:").place(x=220, y=70)
    ttk.Label(result_frame, text=score).place(x=270, y=70)

    ttk.Label(result_frame, text="GENRES:").place(x=220, y=90)
    ttk.Label(result_frame, text=genres).place(x=280, y=90)

    ttk.Label(result_frame, text="EPISODES:").place(x=220, y=110)
    ttk.Label(result_frame, text=episodes).place(x=290, y=110)

    ttk.Label(result_frame, text="STATUS:").place(x=220, y=130)
    ttk.Label(result_frame, text=status).place(x=280, y=130)

    show_description(result_frame, description)