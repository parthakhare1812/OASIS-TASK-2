import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# 1. Load the Dataset
# Ensure you have downloaded the CSV from the link in your task and named it 'Unemployment_in_India.csv'
try:
    df = pd.read_csv('Unemployment_in_India.csv')
except FileNotFoundError:
    print("Error: 'Unemployment_in_India.csv' not found. Please download the dataset first.")
    exit()

# 2. Data Preprocessing
# The standard dataset often has trailing spaces in column names (e.g., " Region"), so we strip them.
df.columns = df.columns.str.strip()

print("Original Columns:", df.columns.tolist())

# Convert 'Date' column to datetime format for time-series analysis
df['Date'] = pd.to_datetime(df['Date'].str.strip(), format='%d-%m-%Y') # Adjust format if necessary based on your csv

# Check for missing values and drop them (if any)
print(f"\nMissing values before cleaning:\n{df.isnull().sum()}")
df = df.dropna()

# Add a 'Month' column for easier analysis
df['Month'] = df['Date'].dt.month_name()

# 3. Analysis: Unemployment Rate Over Time (The Covid Spike)
# We group by Date to see the national trend
avg_unemployment = df.groupby('Date')['Estimated Unemployment Rate (%)'].mean().reset_index()

# 4. Visualization
plt.figure(figsize=(10, 6))
sns.set_style("whitegrid")

# Plotting the trend
sns.lineplot(data=avg_unemployment, x='Date', y='Estimated Unemployment Rate (%)', marker='o', color='red')

plt.title('Impact of Covid-19 on Unemployment Rate (Time Series Analysis)', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Average Unemployment Rate (%)', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 5. State-wise Analysis (Bar Chart)
plt.figure(figsize=(12, 8))
state_avg = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values(ascending=False).reset_index()

sns.barplot(data=state_avg, x='Estimated Unemployment Rate (%)', y='Region', palette='viridis')
plt.title('Average Unemployment Rate by State', fontsize=16)
plt.xlabel('Unemployment Rate (%)')
plt.ylabel('State')
plt.tight_layout()
plt.show()

print("\nAnalysis Complete. The sharp spike in early 2020 (visible in the line plot) corresponds to the Covid-19 lockdown periods.")