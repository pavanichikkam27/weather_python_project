
import requests
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
print(os.listdir())


# ---------------------- GET LOCATION ----------------------
def get_location(city):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if "results" in data and len(data["results"]) > 0:
            result = data["results"][0]
            return result["latitude"], result["longitude"]
        else:
            return None, None
    except Exception as e:
        print("Location Error:", e)
        return None, None


# ---------------------- GET WEATHER ----------------------
def get_weather(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=auto"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        print(data)   # for debugging (you can remove later)

        if "current_weather" in data:
            temp = data["current_weather"]["temperature"]
            wind = data["current_weather"]["windspeed"]
            return temp, wind
        else:
            return None, None
    except Exception as e:
        print("Weather Error:", e)
        return None, None


# ---------------------- BUTTON FUNCTION ----------------------
def show_weather():
    city = city_entry.get().strip()

    if city == "":
        messagebox.showwarning("Input Error", "Please enter a city name")
        return

    result_label.config(text="Fetching weather data...")
    app.update()

    lat, lon = get_location(city)

    if lat is None:
        messagebox.showerror("Error", "City not found")
        result_label.config(text="Weather data will be displayed here")
        return

    temp, wind = get_weather(lat, lon)

    if temp is None:
        messagebox.showerror("Error", "Weather not available")
        result_label.config(text="Weather data will be displayed here")
    else:
        result_label.config(
            text=f"City: {city.title()}\n\nTemperature: {temp} °C\nWind Speed: {wind} km/h"
        )


# ---------------------- GUI ----------------------
app = tk.Tk()
app.title("Weather App - Level 7")
app.geometry("400x400")
app.resizable(False, False)

# ---------- ICON ----------
try:
    app.iconbitmap("icon_image.ico")
except:
    print("Icon not found")

# ---------- BACKGROUND IMAGE ----------
try:
    bg_image = Image.open(r"C:\Users\pavan\OneDrive\Desktop\weather_app\bg_image.jpg")
    bg_image = bg_image.resize((400, 400))
    bg_photo = ImageTk.PhotoImage(bg_image)

    bg_label = tk.Label(app, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
except:
    print("Background image not found")


# ---------- WIDGETS ----------
title = tk.Label(app, text="🌦 Weather App", font=("Arial", 20, "bold"), bg="white")
title.pack(pady=10)

tk.Label(app, text="Enter City Name:", font=("Arial", 12), bg="white").pack(pady=5)

city_entry = tk.Entry(app, font=("Arial", 14), width=20)
city_entry.pack(pady=5)

tk.Button(app, text="Get Weather", font=("Arial", 14), command=show_weather).pack(pady=10)

result_label = tk.Label(
    app,
    text="Weather data will be displayed here",
    font=("Arial", 13),
    bg="white"
)
result_label.pack(pady=10)

app.mainloop()
