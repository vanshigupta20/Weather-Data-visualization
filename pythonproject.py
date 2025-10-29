# Weather Data Visualization (Simple Version)
# Uses Tkinter + NumPy + Matplotlib

import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageTk  # for background scaling


def generate_data():
    """Generate random temperature data for a month (30 days)."""
    days = np.arange(1, 31)  # Days 1 to 30
    temperatures = 25 + 5 * np.sin(days / 5) + np.random.normal(0, 1, 30)
    return days, temperatures

def show_plot():
    """Plot the temperature data."""
    days, temps = generate_data()

    plt.figure(figsize=(8, 5))
    plt.plot(days, temps, marker='o', color='#1E90FF', linewidth=2, label='Temperature')
    plt.title("📈 Daily Temperature Trend", fontsize=14, fontweight='bold', color='#0A3981')
    plt.xlabel("Day", fontsize=12)
    plt.ylabel("Temperature (°C)", fontsize=12)
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.show()

def show_stats():
    """Compute and display basic statistics using NumPy."""
    days, temps = generate_data()
    mean_temp = np.mean(temps)
    variance = np.var(temps)
    minimum = np.min(temps)
    maximum = np.max(temps)

    result = (
        f"🌡️ Temperature Statistics:\n\n"
        f"Average Temperature: {mean_temp:.2f} °C\n"
        f"Variance: {variance:.2f}\n"
        f"Minimum: {minimum:.2f} °C\n"
        f"Maximum: {maximum:.2f} °C"
    )

    messagebox.showinfo("Weather Statistics", result)


# ------------------- GUI Setup -------------------

root = tk.Tk()
root.title("Weather Data Visualization")
root.attributes("-fullscreen", True)
root.resizable(False, False)

# --- Load and Resize Background Image ---
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

bg_image = Image.open("weather1.png")
bg_image = bg_image.resize((screen_width, screen_height), Image.LANCZOS)
photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


overlay = tk.Frame(root, bg="#D6EAF8")  # light transparent white overlay
overlay.place(relx=0.5, rely=0.5, anchor="center")
overlay = tk.Frame(
    root,
    bg="#E3F2FD",      
    bd=3,
    relief="solid",    
    highlightbackground="#1E90FF",  # bright blue outline
    highlightthickness=3
)
overlay.place(relx=0.5, rely=0.5, anchor="center")

# --- Title Label ---
title = tk.Label(
    overlay,
    text="Weather Data Visualization",
    font=("Segoe UI Black", 48, "bold"),
    fg="#0A3981",
    bg="#D6EAF8"
)
title.pack(pady=(20, 10))

# --- Description ---

desc = tk.Label(
    overlay,
    text="Analyze and visualize monthly temperature data with insights.",
    font=("Segoe UI", 20),
    fg="#003366",
    bg="#D6EAF8"
)
desc.pack(pady=(5, 30))

# --- Button Styling ---
button_style = {
    "font": ("Segoe UI Semibold", 20),
    "bg": "#0A3981",
    "fg": "white",
    "activebackground": "#1E90FF",
    "activeforeground": "white",
    "relief": "flat",
    "bd": 0,
    "width": 22,
    "height": 1,
    "cursor": "hand2"
}

# --- Buttons ---
btn_plot = tk.Button(overlay, text="📊 Show Temperature Plot", command=show_plot, **button_style)
btn_plot.pack(pady=10)

btn_stats = tk.Button(overlay, text="📈 Show Statistics", command=show_stats, **button_style)
btn_stats.pack(pady=10)

btn_exit = tk.Button(overlay, text="❌ Exit", command=root.destroy, **button_style)
btn_exit.pack(pady=20)



# --- Hover Effects for Buttons ---
def on_enter(e):
    e.widget.config(bg="#1E90FF")

def on_leave(e):
    e.widget.config(bg="#0A3981")

for btn in [btn_plot, btn_stats, btn_exit]:
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

root.mainloop()
