
import pandas as pd

df = pd.read_csv("dataset/commits.csv")

print("Dataset loaded successfully!")
print("\nFirst 5 records:")
print(df.head())

print("\nCategory distribution:")
print(df["category"].value_counts())

print("\nTotal records:", len(df))
