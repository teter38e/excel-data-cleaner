from pathlib import Path
import pandas as pd

print("Current folder:", Path.cwd())
print("Script folder:", Path(__file__).resolve().parent)
df = pd.read_excel("excel-data-cleaner/Data/Input/sample_input.xlsx")
print(df.head())
isnan_values = df.isnull().sum()
print("\nMissing values before cleaning:")
print(isnan_values)
dup = df.duplicated().sum()
print("\nDuplicates found:", dup)
print(df.columns)

df = df.drop_duplicates()
df["City"] = df["City"].fillna("Unknown")
average_age = df["Age"].mean()
df["Age"] = df["Age"].fillna(average_age)
print("\nMissing values after cleaning:")
print(df.isnull().sum())
print(df)
df.to_excel("excel-data-cleaner/Data/Output/cleaned_data.xlsx", index=False)