"""
-------------------------------------------
   PROFESSIONAL BMI CALCULATOR (PYTHON)
   With GUI + CSV Data Storage + Graph
-------------------------------------------
"""

import tkinter as tk
from tkinter import messagebox
import pandas as pd
import matplotlib.pyplot as plt
import os

# ---------------------------
#  FILE INITIALIZATION
# ---------------------------
FILE_NAME = "bmi_records.csv"

if not os.path.exists(FILE_NAME):
    pd.DataFrame(columns=["Weight", "Height", "BMI", "Category"]).to_csv(FILE_NAME, index=False)


# ---------------------------
#  CORE FUNCTIONS
# ---------------------------

def calculate_bmi(weight, height):
    """Calculate BMI using standard formula."""
    return weight / (height ** 2)


def get_bmi_category(bmi):
    """Return category based on BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal Weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"


def save_bmi_data(weight, height, bmi, category):
    """Append user BMI data into CSV file."""
    df = pd.read_csv(FILE_NAME)
    df.loc[len(df)] = [weight, height, bmi, category]
    df.to_csv(FILE_NAME, index=False)


def plot_bmi_graph():
    """Show BMI trend graph using matplotlib."""
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        messagebox.showinfo("No Data", "No BMI history found.")
        return

    plt.figure(figsize=(8, 5))
    plt.plot(df["BMI"], marker='o', linewidth=2)
    plt.title("BMI Trend Over Time", fontsize=14)
    plt.xlabel("Record Number")
    plt.ylabel("BMI Value")
    plt.grid(True)
    plt.show()


# ---------------------------
#  GUI FUNCTIONALITY
# ---------------------------

def handle_calculate():
    """Validate input, calculate BMI, update UI and save data."""
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror("Invalid Input", "Enter positive numeric values.")
            return

        bmi = calculate_bmi(weight, height)
        category = get_bmi_category(bmi)

        result_label.config(
            text=f"BMI: {bmi:.2f}\nCategory: {category}",
            fg="blue",
            font=("Arial", 12, "bold")
        )

        # Save record
        save_bmi_data(weight, height, bmi, category)

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter numeric values only.")


# ---------------------------
#  GUI DESIGN
# ---------------------------

root = tk.Tk()
root.title("Professional BMI Calculator")
root.geometry("360x350")
root.resizable(False, False)

title = tk.Label(root, text="BMI CALCULATOR", font=("Arial", 16, "bold"), fg="#0A79DF")
title.pack(pady=10)

# Weight Input
tk.Label(root, text="Enter Weight (kg):", font=("Arial", 11)).pack()
weight_entry = tk.Entry(root, font=("Arial", 11), justify='center')
weight_entry.pack(pady=5)

# Height Input
tk.Label(root, text="Enter Height (meters):", font=("Arial", 11)).pack()
height_entry = tk.Entry(root, font=("Arial", 11), justify='center')
height_entry.pack(pady=5)

# Calculate Button
calc_btn = tk.Button(
    root,
    text="Calculate BMI",
    font=("Arial", 12, "bold"),
    bg="#22A6B3",
    fg="white",
    width=20,
    command=handle_calculate
)
calc_btn.pack(pady=15)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# Graph Button
graph_btn = tk.Button(
    root,
    text="Show BMI Trend Graph",
    font=("Arial", 11, "bold"),
    bg="#6AB04A",
    fg="white",
    width=22,
    command=plot_bmi_graph
)
graph_btn.pack(pady=10)

# Run Application
root.mainloop()
