from tkinter import *
import tkinter as tk
import planten
import weatherapp
import smarthome

window = tk.Tk()
window.geometry("1000x650")
window.title("Farmit - Dashboard")
window.config(background="#000000")


window.rowconfigure(0, weight=1)
window.columnconfigure(1, weight=1)

sidebar = tk.Frame(window, bg="#28282B", width=250)
sidebar.pack(side=tk.LEFT, fill=tk.Y)

content_frame = tk.Frame(window, bg="#000000")
content_frame.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)


def toon_app(app_naam):
    for widget in content_frame.winfo_children():
        widget.destroy()

    if app_naam == "planten":
        planten.open_planten_overzicht(content_frame)
        return

    titel = tk.Label(content_frame, text=app_naam, fg="white", bg="#000000", font=("Arial", 18, "bold"))
    titel.pack(pady=20, anchor="w", padx=50)

    if app_naam == "weer":
        weatherapp.maak_weer_scherm(content_frame)
        tk.Label(content_frame, text="het weer van de komende week .", fg="gray", bg="#000000",
                 font=("Arial", 12)).pack(anchor="w", padx=50)

    elif app_naam == "smart home":
        smarthome(content_frame)
        tk.Label(content_frame, text="informatie over thuis.", fg="gray", bg="#000000",
                 font=("Arial", 12)).pack(anchor="w", padx=50)

    elif app_naam == "Instellingen":
        tk.Label(content_frame, text="verander hier de naam van de planten.", fg="gray", bg="#000000",
                 font=("Arial", 12)).pack(anchor="w", padx=50)



apps_lijst = [
    "planten",
    "weer",
    "smart home",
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
        anchor="w",
        padx=20
    )
    knop.pack(pady=8, padx=10, fill=tk.X)

toon_app("planten")

window.mainloop()