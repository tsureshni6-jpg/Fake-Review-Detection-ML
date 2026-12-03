import pandas as pd

# Load dataset
df = pd.read_csv("Fake_Reviews.csv")

# Remove duplicates and missing values
df = df.drop_duplicates()
df = df.dropna()

# Keep only required columns
df = df[["review_text", "is_fake"]]

# Convert review text to string
df["review_text"] = df["review_text"].astype(str)

print("Preprocessing completed!")
print("Shape:", df.shape)
print("\nSample data:")
print(df.head())