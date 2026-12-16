import tkinter as tk
from tkinter import messagebox, ttk

invoer = "invoer_weer.txt"
output = "apparaat_out.txt"


def aantal_dagen(input_file):
    try:
        with open(input_file, "r", encoding="utf-8") as file:
            lijnen = file.readlines()[1:]
        return sum(1 for regel in lijnen if regel.strip())
    except FileNotFoundError:
        return 0


def auto_bereken(input_file, output_file):
    with open(input_file, "r", encoding="utf-8") as infile:
        lijnen = infile.readlines()[1:]

    output_regels = []
    for regel in lijnen:
        if not regel.strip():
            continue

        delen = regel.strip().split()
        datum = delen[0]
        num_people = int(delen[1])
        temp_setpoint = float(delen[2])
        temp_outside = float(delen[3])
        precip = float(delen[4])

        temp_diff = temp_setpoint - temp_outside
        if temp_diff >= 20:
            cv_waarde = 100
        elif temp_diff >= 10:
            cv_waarde = 50
        else:
            cv_waarde = 0

        ventilatie_waarde = min(4, num_people + 1)
        bewatering_waarde = "True" if precip < 3 else "False"

        output_regels.append(
            f"{datum};{cv_waarde};{ventilatie_waarde};{bewatering_waarde}\n"
        )

    with open(output_file, "w", encoding="utf-8") as outfile:
        outfile.writelines(output_regels)

    return len(output_regels)


def overwrite_settings(output_file, gekozen_datum, systeem_keuze, nieuwe_waarde):
    with open(output_file, "r", encoding="utf-8") as file:
        regels = file.readlines()

    gevonden_index = -1
    for i, regel in enumerate(regels):
        if not regel.strip():
            continue
        onderdelen = regel.strip().split(";")
        if onderdelen[0] == gekozen_datum:
            gevonden_index = i
            break

    if gevonden_index == -1:
        raise ValueError(f"Datum '{gekozen_datum}' niet gevonden in {output_file}.")

    datum, cv, ventilatie, bewatering = regels[gevonden_index].strip().split(";")

    if systeem_keuze == "CV-ketel (0-100)":
        val = int(nieuwe_waarde)
        if not (0 <= val <= 100):
            raise ValueError("CV-ketel moet tussen 0 en 100 liggen.")
        cv = str(val)

    elif systeem_keuze == "Ventilatie (0-4)":
        val = int(nieuwe_waarde)
        if not (0 <= val <= 4):
            raise ValueError("Ventilatie moet tussen 0 en 4 liggen.")
        ventilatie = str(val)

    elif systeem_keuze == "Bewatering (0=False, 1=True)":
        if nieuwe_waarde == "0":
            bewatering = "False"
        elif nieuwe_waarde == "1":
            bewatering = "True"
        else:
            raise ValueError("Gebruik 0 voor False of 1 voor True.")

    regels[gevonden_index] = f"{datum};{cv};{ventilatie};{bewatering}\n"

    with open(output_file, "w", encoding="utf-8") as file:
        file.writelines(regels)


def start_app():
    root = tk.Tk()
    root.title("Smart Home Controller")
    root.geometry("760x440")
    root.minsize(680, 400)

    # 1. Topbalk
    top_frame = ttk.Frame(root, padding=(16, 12))
    top_frame.pack(fill="x")

    ttk.Label(
        top_frame,
        text="Smart Home Controller",
        font=("Segoe UI", 16, "bold"),
    ).pack(side="left")

    dagen_var = tk.StringVar(value="Dagen: 0")
    ttk.Label(
        top_frame,
        textvariable=dagen_var,
        font=("Segoe UI", 10, "bold"),
    ).pack(side="right")

    ttk.Separator(root, orient="horizontal").pack(fill="x")

    # Hoofdgebied met 2 kolommen
    main_frame = ttk.Frame(root, padding=16)
    main_frame.pack(fill="both", expand=True)
    main_frame.columnconfigure(0, weight=1)
    main_frame.columnconfigure(1, weight=1)
    main_frame.rowconfigure(0, weight=1)

    # 2. Linkerpaneel: Automatisch berekenen & status
    left_card = ttk.LabelFrame(main_frame, text="Automatisering", padding=14)
    left_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

    ttk.Label(
        left_card,
        text=f"Bronbestand: {INPUT_FILE}\nUitvoerbestand: {OUTPUT_FILE}",
        justify="left",
    ).pack(anchor="w", pady=(0, 12))

    btn_rij = ttk.Frame(left_card)
    btn_rij.pack(fill="x", pady=(0, 12))

    ttk.Label(left_card, text="Meldingen:").pack(anchor="w")
    status_text = tk.Text(left_card, height=10, width=36, state="disabled")
    status_text.pack(fill="both", expand=True, pady=(4, 0))

    # 3. Rechterpaneel: Waarde overschrijven
    right_card = ttk.LabelFrame(main_frame, text="Instelling overschrijven", padding=14)
    right_card.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
    right_card.columnconfigure(1, weight=1)

    ttk.Label(right_card, text="Datum (dd:mm:yy):").grid(
        row=0, column=0, sticky="w", pady=6
    )
    datum_entry = ttk.Entry(right_card)
    datum_entry.grid(row=0, column=1, sticky="ew", pady=6, padx=(8, 0))

    ttk.Label(right_card, text="Systeem:").grid(row=1, column=0, sticky="w", pady=6)
    systeem_var = tk.StringVar(value="CV-ketel (0-100)")
    systeem_box = ttk.Combobox(
        right_card,
        textvariable=systeem_var,
        state="readonly",
        values=[
            "CV-ketel (0-100)",
            "Ventilatie (0-4)",
            "Bewatering (0=False, 1=True)",
        ],
    )
    systeem_box.grid(row=1, column=1, sticky="ew", pady=6, padx=(8, 0))

    ttk.Label(right_card, text="Nieuwe waarde:").grid(
        row=2, column=0, sticky="w", pady=6
    )
    waarde_entry = ttk.Entry(right_card)
    waarde_entry.grid(row=2, column=1, sticky="ew", pady=6, padx=(8, 0))

    # Hulpfuncties binnen start_app() zonder self
    def log(bericht):
        status_text.configure(state="normal")
        status_text.insert("end", f"• {bericht}\n")
        status_text.see("end")
        status_text.configure(state="disabled")

    def ververs_dagen():
        dagen = aantal_dagen(INPUT_FILE)
        dagen_var.set(f"Beschikbare dagen: {dagen}")
        if dagen == 0:
            log(f"'{INPUT_FILE}' niet gevonden of leeg.")
        else:
            log(f"{dagen} dag(en) gevonden in '{INPUT_FILE}'.")

    def uitvoeren_auto_bereken():
        try:
            aantal = auto_bereken(INPUT_FILE, OUTPUT_FILE)
            log(f"{aantal} regel(s) berekend en opgeslagen in '{OUTPUT_FILE}'.")
            messagebox.showinfo("Gereed", f"Opgeslagen in '{OUTPUT_FILE}'.")
        except FileNotFoundError:
            fout = f"Bestand '{INPUT_FILE}' niet gevonden."
            log(fout)
            messagebox.showerror("Fout", fout)
        except Exception as e:
            fout = f"Fout bij berekenen: {e}"
            log(fout)
            messagebox.showerror("Fout", fout)

    def uitvoeren_overschrijven():
        datum = datum_entry.get().strip()
        systeem = systeem_var.get()
        waarde = waarde_entry.get().strip()

        if not datum or not waarde:
            messagebox.showwarning(
                "Ontbrekende invoer", "Vul zowel datum als waarde in."
            )
            return

        try:
            overwrite_settings(OUTPUT_FILE, datum, systeem, waarde)
            bericht = f"{datum} bijgewerkt ({systeem} -> {waarde})."
            log(bericht)
            waarde_entry.delete(0, "end")
            messagebox.showinfo("Opgeslagen", bericht)
        except FileNotFoundError:
            fout = f"'{OUTPUT_FILE}' bestaat nog niet. Bereken eerst de apparaten."
            log(fout)
            messagebox.showerror("Bestand ontbreekt", fout)
        except ValueError as e:
            log(str(e))
            messagebox.showerror("Ongeldige invoer", str(e))
        except Exception as e:
            fout = f"Fout bij opslaan: {e}"
            log(fout)
            messagebox.showerror("Fout", fout)

    ttk.Button(
        btn_rij,
        text="Aantal dagen controleren",
        command=ververs_dagen,
    ).pack(side="left", padx=(0, 8))

    ttk.Button(
        btn_rij,
        text="Alle apparaten berekenen",
        command=uitvoeren_auto_bereken,
    ).pack(side="left")

    ttk.Button(
        right_card,
        text="Waarde opslaan",
        command=uitvoeren_overschrijven,
    ).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(14, 0))

    ttk.Label(
        right_card,
        text="Tip: voer eerst 'Alle apparaten berekenen' uit\nom het uitvoerbestand aan te maken.",
        foreground="#555555",
    ).grid(row=4, column=0, columnspan=2, sticky="w", pady=(14, 0))

    ververs_dagen()
    root.mainloop()


if __name__ == "__main__":
    start_app()