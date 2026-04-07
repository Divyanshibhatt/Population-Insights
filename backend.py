"""
INSTRUCTIONS:

1. Install libraries:
   pip install pandas numpy matplotlib

2. Keep CSV file in same folder

3. Run:
   python backend.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
def load_data(file_path):
    df = pd.read_csv(file_path)

    # Clean column names
    df.columns = df.columns.str.strip()

    # Remove missing values
    df = df.dropna()

    # 🔥 FIX: Convert Age safely to numbers
    df['Age'] = pd.to_numeric(df['Age'], errors='coerce')

    # Remove invalid Age rows
    df = df.dropna(subset=['Age'])

    df['Age'] = df['Age'].astype(int)

    return df

# Show first 5 rows
def show_data(df):
    print("\nFirst 5 Rows:\n")
    print(df.head())

# Analysis
def analyze_data(df):
    total_pop = np.sum(df['Total Persons'])
    total_males = np.sum(df['Total Males'])
    total_females = np.sum(df['Total Females'])

    rural_pop = np.sum(df['Rural Persons'])
    urban_pop = np.sum(df['Urban Persons'])

    # Dependency Ratio
    young = df[df['Age'] <= 14]['Total Persons'].sum()
    working = df[(df['Age'] >= 15) & (df['Age'] <= 64)]['Total Persons'].sum()
    old = df[df['Age'] >= 65]['Total Persons'].sum()

    dependency_ratio = ((young + old) / working) * 100 if working != 0 else 0

    print("\n--- Analysis ---")
    print("Total Population:", total_pop)
    print("Total Males:", total_males)
    print("Total Females:", total_females)
    print("Rural Population:", rural_pop)
    print("Urban Population:", urban_pop)
    print("Dependency Ratio:", round(dependency_ratio, 2))

# Basic graphs
def plot_graphs(df):
    males = np.sum(df['Total Males'])
    females = np.sum(df['Total Females'])

    plt.figure()
    plt.bar(['Males', 'Females'], [males, females])
    plt.title("Male vs Female Population")
    plt.xlabel("Gender")
    plt.ylabel("Population")
    plt.grid()

    rural = np.sum(df['Rural Persons'])
    urban = np.sum(df['Urban Persons'])

    plt.figure()
    plt.bar(['Rural', 'Urban'], [rural, urban])
    plt.title("Rural vs Urban Population")
    plt.xlabel("Residence")
    plt.ylabel("Population")
    plt.grid()

# Advanced graphs
def advanced_graphs(df):
    # Avoid division error
    df = df[df['Total Males'] > 0]

    age = df['Age']
    males = df['Total Males']
    females = df['Total Females']

    # Population Pyramid
    plt.figure(figsize=(8,6))
    plt.barh(age, -males, label='Males')
    plt.barh(age, females, label='Females')
    plt.xlabel("Population")
    plt.ylabel("Age")
    plt.title("Population Pyramid")
    plt.legend()
    plt.grid()

    # Sex Ratio by Age
    sex_ratio = (females / males) * 1000

    plt.figure()
    plt.plot(age, sex_ratio)
    plt.title("Sex Ratio by Age")
    plt.xlabel("Age")
    plt.ylabel("Females per 1000 Males")
    plt.grid()

    plt.show()

# Main function
def main():
    file_path = "population_project.csv"  # keep file in same folder

    df = load_data(file_path)

    show_data(df)
    analyze_data(df)
    plot_graphs(df)
    advanced_graphs(df)

# Run program
if __name__ == "__main__":
    main()