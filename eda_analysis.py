import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("Books_Data.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset Information
print("\nDataset Info:")
print(df.info())

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Summary Statistics
print("\nSummary:")
print(df.describe(include='all'))

# Count Ratings
print("\nRatings Count:")
print(df["Rating"].value_counts())

# Plot Rating Distribution
df["Rating"].value_counts().plot(kind="bar")

plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.show()