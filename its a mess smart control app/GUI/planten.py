import tkinter as tk


def haal_plant_info_op(plant_naam):
    database_data = {
        "Plant 1": {"soort": "aardappel", "vochtigheid": "65%", "temperatuur": "21°C"},
        "Plant 2": {"soort": "wortel", "vochtigheid": "40%", "temperatuur": "19°C"},
        "Plant 3": {"soort": "boerenkool", "vochtigheid": "20%", "temperatuur": "24°C"},
    }
    return database_data.get(plant_naam, {})


def open_planten_overzicht(parent_frame):
    for widget in parent_frame.winfo_children():
        widget.destroy()

    titel = tk.Label(
        parent_frame,
        text="planten",
        fg="white",
        bg="#000000",
        font=("Arial", 18, "bold"),
    )
    titel.pack(pady=20, anchor="w", padx=50)

    for plant in ["Plant 1", "Plant 2", "Plant 3"]:
        knop = tk.Button(
            parent_frame,
            text=plant,
            command=lambda p=plant: open_plant_details(parent_frame, p),
            bg="#333333",
            fg="white",
            activebackground="#FFFFFF",
            activeforeground="white",
            font=("Arial", 12, "bold"),
            relief=tk.FLAT,
            anchor="w",
            padx=20,
            pady=8,
            width=20,
        )
        knop.pack(pady=6, padx=50, anchor="w")


def open_plant_details(parent_frame, plant_naam):
    for widget in parent_frame.winfo_children():
        widget.destroy()

    terug_knop = tk.Button(
        parent_frame,
        text="← Terug",
        command=lambda: open_planten_overzicht(parent_frame),
        bg="#333333",
        fg="white",
        activebackground="#FFFFFF",
        activeforeground="white",
        font=("Arial", 10, "bold"),
        relief=tk.FLAT,
        padx=12,
        pady=6,
    )
    terug_knop.pack(pady=(20, 10), anchor="w", padx=50)

    titel = tk.Label(
        parent_frame,
        text=plant_naam,
        fg="white",
        bg="#000000",
        font=("Arial", 18, "bold"),
    )
    titel.pack(pady=(5, 15), anchor="w", padx=50)

    info = haal_plant_info_op(plant_naam)
    for sleutel, waarde in info.items():
        tk.Label(
            parent_frame,
            text=f"{sleutel.capitalize()}: {waarde}",
            fg="gray",
            bg="#000000",
            font=("Arial", 12),
        ).pack(pady=4, anchor="w", padx=50)