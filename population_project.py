import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
def load_data(file_path):
    df = pd.read_csv(file_path)

    # Clean column names (remove extra spaces)
    df.columns = df.columns.str.strip()

    # Remove missing values
    df = df.dropna()

    return df

# Show data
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

    print("\n--- Analysis ---")
    print("Total Population:", total_pop)
    print("Total Males:", total_males)
    print("Total Females:", total_females)
    print("Rural Population:", rural_pop)
    print("Urban Population:", urban_pop)

# Graphs
def plot_graphs(df):
    # Total Male vs Female
    males = np.sum(df['Total Males'])
    females = np.sum(df['Total Females'])

    plt.figure()
    plt.bar(['Males', 'Females'], [males, females])
    plt.title("Male vs Female Population")
    plt.xlabel("Gender")
    plt.ylabel("Population")
    plt.grid()

    # Rural vs Urban
    rural = np.sum(df['Rural Persons'])
    urban = np.sum(df['Urban Persons'])

    plt.figure()
    plt.bar(['Rural', 'Urban'], [rural, urban])
    plt.title("Rural vs Urban Population")
    plt.xlabel("Residence")
    plt.ylabel("Population")
    plt.grid()

    plt.show()

# Main function
def main():
    file_path = input("Enter CSV file path: ")
    
    df = load_data(file_path)
    
    show_data(df)
    analyze_data(df)
    plot_graphs(df)

if __name__ == "__main__":
    main()