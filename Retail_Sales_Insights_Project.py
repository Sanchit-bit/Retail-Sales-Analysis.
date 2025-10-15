# Retail_Sales_Insights_Project.py
# --------------------------------
# Author: Sanchit Saini
# Description: Data analysis and visualization of retail sales trends using Matplotlib + Seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load local dataset
data = pd.read_csv('retail_sales.csv')

# Display basic info
print("\n🧾 Dataset Overview:")
print(data.head(), "\n")
print("📈 Summary Stats:")
print(data.describe(), "\n")

# Convert Month column to datetime
data['Month'] = pd.to_datetime(data['Month'])

# --- Trend 1: Monthly Sales Over Time ---
plt.figure(figsize=(10,5))
sns.lineplot(x='Month', y='Sales', data=data, marker='o')
plt.title('Monthly Retail Sales Trend', fontsize=14)
plt.xlabel('Month')
plt.ylabel('Sales ($)')
plt.grid(True)
plt.tight_layout()
plt.show()

# --- Trend 2: Average Sales by Category ---
plt.figure(figsize=(8,5))
sns.barplot(x='Category', y='Sales', data=data, estimator='mean')
plt.title('Average Sales by Category', fontsize=14)
plt.tight_layout()
plt.show()

# --- Trend 3: Regional Performance ---
plt.figure(figsize=(8,5))
sns.boxplot(x='Region', y='Sales', data=data)
plt.title('Sales Distribution by Region', fontsize=14)
plt.tight_layout()
plt.show()

print("✅ Retail Sales Analysis Completed Successfully!")
