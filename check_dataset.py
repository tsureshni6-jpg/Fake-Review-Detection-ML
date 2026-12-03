import pandas as pd

df = pd.read_csv("Fake_Reviews.csv")

print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFake/Genuine Count:")
print(df["is_fake"].value_counts())
print("\nDuplicate Rows:")
print(df.duplicated().sum())