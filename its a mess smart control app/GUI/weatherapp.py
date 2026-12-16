from datetime import datetime
import json
import urllib.parse
import urllib.request
import tkinter as tk


def fahrenheit(temp_celcius):
    return 32 + (1.8 * temp_celcius)


def gevoelstemperatuur(temp_celcius, windsnelheid, luchtvochtigheid):
    return temp_celcius - (luchtvochtigheid / 100) * windsnelheid


def weerrapport(temp_celcius, windsnelheid, luchtvochtigheid):
    gevoel_temp = gevoelstemperatuur(temp_celcius, windsnelheid, luchtvochtigheid)

    if gevoel_temp < 0 and windsnelheid > 10:
        return "Het is heel koud en het stormt! Verwarming helemaal aan!"
    elif gevoel_temp < 0 and windsnelheid <= 10:
        return "Het is behoorlijk koud! Verwarming aan op de benedenverdieping!"
    elif 0 <= gevoel_temp < 10 and windsnelheid > 12:
        return "Het is best koud en het waait; verwarming aan en roosters dicht!"
    elif 0 <= gevoel_temp < 10 and windsnelheid <= 12:
        return "Het is een beetje koud, elektrische kachel aan!"
    elif 10 <= gevoel_temp < 22:
        return "Heerlijk weer, niet te koud of te warm."
    else:
        return "Warm! Airco aan!"


def zoek_coordinaten(stad_naam):
    veilige_naam = urllib.parse.quote(stad_naam)
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={veilige_naam}&count=1&language=nl"

    with urllib.request.urlopen(geo_url) as response:
        data = json.loads(response.read().decode())
        resultaten = data.get("results")
        if not resultaten:
            return None
        eerste = resultaten[0]
        return {
            "naam": eerste["name"],
            "land": eerste.get("country", ""),
            "lat": eerste["latitude"],
            "lon": eerste["longitude"],
        }


def maak_weer_scherm(content_frame):
    tk.Label(
        content_frame,
        text="Zoek een stad:",
        fg="white",
        bg="#000000",
        font=("Arial", 12, "bold"),
    ).pack(anchor="w", padx=50, pady=(10, 4))

    zoek_frame = tk.Frame(content_frame, bg="#000000")
    zoek_frame.pack(anchor="w", padx=50, pady=(0, 10))

    stad_var = tk.StringVar(value="Amsterdam")
    stad_entry = tk.Entry(
        zoek_frame,
        textvariable=stad_var,
        font=("Arial", 11),
        bg="#28282B",
        fg="white",
        insertbackground="white",
        width=22,
    )
    stad_entry.pack(side=tk.LEFT, padx=(0, 8), ipady=4)

    lbl_temp = tk.Label(
        content_frame, text="Temperatuur laden...", fg="gray", bg="#000000", font=("Arial", 11)
    )
    lbl_temp.pack(anchor="w", padx=50, pady=2)

    lbl_wind = tk.Label(
        content_frame, text="Windsnelheid laden...", fg="gray", bg="#000000", font=("Arial", 11)
    )
    lbl_wind.pack(anchor="w", padx=50, pady=2)

    lbl_advies = tk.Label(
        content_frame, text="", fg="cyan", bg="#000000", font=("Arial", 11, "italic")
    )
    lbl_advies.pack(anchor="w", padx=50, pady=(5, 12))

    tk.Label(
        content_frame,
        text="Komende 7 dagen:",
        fg="lightgray",
        bg="#000000",
        font=("Arial", 11, "bold"),
    ).pack(anchor="w", padx=50, pady=(0, 4))

    forecast_frame = tk.Frame(content_frame, bg="#000000")
    forecast_frame.pack(anchor="w", padx=50, pady=2)

    def laad_weer_data(*args):
        gekozen_stad = stad_var.get().strip()
        if not gekozen_stad:
            return

        for widget in forecast_frame.winfo_children():
            widget.destroy()

        try:
            locatie = zoek_coordinaten(gekozen_stad)
            if not locatie:
                lbl_temp.config(text=f"Stad '{gekozen_stad}' niet gevonden.", fg="red")
                lbl_wind.config(text="")
                lbl_advies.config(text="")
                return

            lat = locatie["lat"]
            lon = locatie["lon"]
            gevonden_naam = f"{locatie['naam']} ({locatie['land']})"

            url = (
                f"https://api.open-meteo.com/v1/forecast"
                f"?latitude={lat}&longitude={lon}"
                f"&current=temperature_2m,wind_speed_10m,relative_humidity_2m"
                f"&daily=temperature_2m_max,temperature_2m_min,precipitation_sum"
                f"&timezone=auto&forecast_days=7"
            )

            with urllib.request.urlopen(url) as response:
                data = json.loads(response.read().decode())
                current = data["current"]
                daily = data["daily"]

                temp = current["temperature_2m"]
                wind = current["wind_speed_10m"]
                vocht = current["relative_humidity_2m"]
                temp_f = fahrenheit(temp)
                rapport = weerrapport(temp, wind, vocht)

                lbl_temp.config(
                    text=f"Weer in {gevonden_naam} — {temp:.1f} °C ({temp_f:.1f} °F)",
                    fg="white",
                )
                lbl_wind.config(
                    text=f"Windsnelheid: {wind:.1f} km/u | Luchtvochtigheid: {vocht}%",
                    fg="white",
                )
                lbl_advies.config(text=f"Advies: {rapport}")

                dagen = daily.get("time", [])
                min_temps = daily.get("temperature_2m_min", [])
                max_temps = daily.get("temperature_2m_max", [])
                regen = daily.get("precipitation_sum", [])

                for i in range(len(dagen)):
                    datum_str = datetime.strptime(dagen[i], "%Y-%m-%d").strftime("%a %d-%m")
                    regel = (
                        f"{datum_str:<10} | min: {min_temps[i]:.1f}°C  "
                        f"max: {max_temps[i]:.1f}°C  | regen: {regen[i]:.1f} mm"
                    )
                    tk.Label(
                        forecast_frame,
                        text=regel,
                        fg="gray",
                        bg="#000000",
                        font=("Consolas", 10),
                    ).pack(anchor="w", pady=2)

        except Exception as e:
            lbl_temp.config(text=f"Fout bij ophalen weergegevens: {e}", fg="red")

    zoek_btn = tk.Button(
        zoek_frame,
        text="Zoeken",
        command=laad_weer_data,
        bg="#333333",
        fg="white",
        font=("Arial", 10, "bold"),
    )
    zoek_btn.pack(side=tk.LEFT)

    stad_entry.bind("<Return>", laad_weer_data)

    laad_weer_data()