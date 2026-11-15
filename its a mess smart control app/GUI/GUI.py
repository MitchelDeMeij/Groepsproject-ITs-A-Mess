# widgets = gui elements buttons textboxes labels images
# windows = serves as a container for widgets

from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import tkinter as tk


window = tk.Tk()
window.geometry("1000x650")
window.title("Studentencheck - Dashboard")
window.config(background="#000000")

try:
    icon = ImageTk.PhotoImage(file="../PNG pictures/schoolsupplies.jpg")
    window.iconphoto(True, icon)
except Exception as e:
    print("Icoon kon niet geladen worden:", e)

window.rowconfigure(0, weight=1)
window.columnconfigure(1, weight=1)

sidebar = tk.Frame(window, bg="#1a1a1a", width=250)
sidebar.pack(side=tk.LEFT, fill=tk.Y)

content_frame = tk.Frame(window, bg="#000000")
content_frame.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)


def toon_app(app_naam):
    for widget in content_frame.winfo_children():
        widget.destroy()

    titel = tk.Label(content_frame, text=app_naam, fg="white", bg="#000000", font=("Arial", 18, "bold"))
    titel.pack(pady=20, anchor="w", padx=50)

    if app_naam == "Plant 1":
        tk.Label(content_frame, text="informatie over plant 1.", fg="gray", bg="#000000",
                 font=("Arial", 12)).pack(anchor="w", padx=50)

    elif app_naam == "Plant 2":
        tk.Label(content_frame, text="informatie over plant 2 .", fg="gray", bg="#000000",
                 font=("Arial", 12)).pack(anchor="w", padx=50)

    elif app_naam == "Plant 3":
        tk.Label(content_frame, text="informatie over plant 3.", fg="gray", bg="#000000",
             font=("Arial", 12)).pack(anchor="w", padx=50)

    elif app_naam == "Instellingen":
        tk.Label(content_frame, text="verander hier de naam van de planten.", fg="gray", bg="#000000",
                 font=("Arial", 12)).pack(anchor="w", padx=50)



apps_lijst = [
    "Plant 1",
    "Plant 2",
    "Plant 3",
    "Instellingen",
]

for app in apps_lijst:
    knop = tk.Button(
        sidebar,
        text=app,
        command=lambda a=app: toon_app(a),
        bg="#333333",
        fg="white",
        font=("Arial", 11, "bold"),
        relief=FLAT,
        activebackground="#555555",
        activeforeground="white",
        anchor="w",
        padx=20
    )
    knop.pack(pady=8, padx=10, fill=tk.X)

toon_app("Plant 1")

window.mainloop()