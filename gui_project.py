import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = None

# ---------------- FIRST PAGE ----------------
def start_app():
    name = name_entry.get()
    
    if name == "":
        messagebox.showwarning("Warning", "Please enter your name!")
        return
    
    welcome_label.config(text=f"Welcome, {name} 👋")
    first_frame.pack_forget()
    main_frame.pack(fill="both", expand=True)

# ---------------- LOAD DATA ----------------
def load_file():
    global df
    file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    
    if file_path:
        try:
            df = pd.read_csv(file_path)
            df.columns = df.columns.str.strip()
            df = df.dropna()

            df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
            df = df.dropna(subset=['Age'])
            df['Age'] = df['Age'].astype(int)

            messagebox.showinfo("Success", "File Loaded Successfully!")
        except:
            messagebox.showerror("Error", "Invalid File!")

# ---------------- ANALYSIS ----------------
def show_analysis():
    if df is None:
        messagebox.showwarning("Warning", "Upload file first!")
        return

    total = np.sum(df['Total Persons'])
    males = np.sum(df['Total Males'])
    females = np.sum(df['Total Females'])

    result = f"""
Total Population: {total}
Males: {males}
Females: {females}
"""
    output_text.delete(1.0, tk.END)
    output_text.insert(tk.END, result)

# ---------------- GRAPHS ----------------
def graph_gender():
    if df is None:
        messagebox.showwarning("Warning", "Upload file first!")
        return

    plt.figure()
    plt.bar(['Males', 'Females'],
            [np.sum(df['Total Males']), np.sum(df['Total Females'])])
    plt.title("Male vs Female Population")
    plt.grid()
    plt.show()

def graph_residence():
    if df is None:
        messagebox.showwarning("Warning", "Upload file first!")
        return

    plt.figure()
    plt.bar(['Rural', 'Urban'],
            [np.sum(df['Rural Persons']), np.sum(df['Urban Persons'])])
    plt.title("Rural vs Urban Population")
    plt.grid()
    plt.show()

def graph_pyramid():
    if df is None:
        messagebox.showwarning("Warning", "Upload file first!")
        return

    temp = df[df['Total Males'] > 0]

    plt.figure(figsize=(8,6))
    plt.barh(temp['Age'], -temp['Total Males'], label='Males')
    plt.barh(temp['Age'], temp['Total Females'], label='Females')
    plt.title("Population Pyramid")
    plt.legend()
    plt.grid()
    plt.show()

def graph_sex_ratio():
    if df is None:
        messagebox.showwarning("Warning", "Upload file first!")
        return

    temp = df[df['Total Males'] > 0]
    ratio = (temp['Total Females'] / temp['Total Males']) * 1000

    plt.figure()
    plt.plot(temp['Age'], ratio)
    plt.title("Sex Ratio by Age")
    plt.grid()
    plt.show()

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Population Insights Dashboard")
root.geometry("750x600")
root.configure(bg="#f5f7fa")

# ---------- FIRST PAGE ----------
first_frame = tk.Frame(root, bg="#f5f7fa")
first_frame.pack(fill="both", expand=True)

tk.Label(first_frame, text="Population Insights",
         font=("Arial", 22, "bold"),
         bg="#f5f7fa", fg="#333").pack(pady=30)

tk.Label(first_frame, text="Enter Your Name",
         font=("Arial", 14),
         bg="#f5f7fa").pack()

name_entry = tk.Entry(first_frame, font=("Arial", 12), width=25)
name_entry.pack(pady=10)

tk.Button(first_frame, text="Start",
          font=("Arial", 12, "bold"),
          bg="#4CAF50", fg="white",
          padx=20, pady=5,
          command=start_app).pack(pady=10)

# ---------- MAIN DASHBOARD ----------
main_frame = tk.Frame(root, bg="#f5f7fa")

welcome_label = tk.Label(main_frame, text="",
                         font=("Arial", 16, "bold"),
                         bg="#f5f7fa")
welcome_label.pack(pady=10)

# Upload + Analysis buttons
top_frame = tk.Frame(main_frame, bg="#f5f7fa")
top_frame.pack(pady=10)

tk.Button(top_frame, text="Upload CSV",
          bg="#2196F3", fg="white",
          font=("Arial", 11),
          width=15, command=load_file).grid(row=0, column=0, padx=10)

tk.Button(top_frame, text="Show Analysis",
          bg="#FF9800", fg="white",
          font=("Arial", 11),
          width=15, command=show_analysis).grid(row=0, column=1, padx=10)

# Graph Section
tk.Label(main_frame, text="Visualizations",
         font=("Arial", 14, "bold"),
         bg="#f5f7fa").pack(pady=10)

graph_frame = tk.Frame(main_frame, bg="#f5f7fa")
graph_frame.pack()

btn_style = {"font": ("Arial", 11), "width": 20, "height": 2}

tk.Button(graph_frame, text="Male vs Female",
          bg="#673AB7", fg="white",
          command=graph_gender, **btn_style).grid(row=0, column=0, padx=10, pady=10)

tk.Button(graph_frame, text="Urban vs Rural",
          bg="#009688", fg="white",
          command=graph_residence, **btn_style).grid(row=0, column=1, padx=10, pady=10)

tk.Button(graph_frame, text="Population Pyramid",
          bg="#E91E63", fg="white",
          command=graph_pyramid, **btn_style).grid(row=1, column=0, padx=10, pady=10)

tk.Button(graph_frame, text="Sex Ratio by Age",
          bg="#3F51B5", fg="white",
          command=graph_sex_ratio, **btn_style).grid(row=1, column=1, padx=10, pady=10)

# Output Box
output_text = tk.Text(main_frame, height=10, width=85,
                      font=("Consolas", 10))
output_text.pack(pady=15)

root.mainloop()