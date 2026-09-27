import pandas as pd

# Load the dataset
df = pd.read_csv("data/netflix_titles.csv")

# Display basic information
print("Dataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())
# Handle missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["date_added"] = df["date_added"].fillna("Not Available")
df["rating"] = df["rating"].fillna("Not Rated")
df["duration"] = df["duration"].fillna("Not Available")
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
# Remove duplicate rows
before_duplicates = len(df)

df = df.drop_duplicates()

after_duplicates = len(df)

print("\nDuplicates Removed:", before_duplicates - after_duplicates)
# Check data types
print("\nData Types:")
print(df.dtypes)
# Convert date_added to datetime
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

print("\nData Type After Conversion:")
print(df["date_added"].dtype)
# Feature Engineering
df["title_length"] = df["title"].str.len()
df["description_length"] = df["description"].str.len()

# Save cleaned dataset
df.to_csv("data/netflix_titles_cleaned.csv", index=False)
print("\nCleaned dataset saved successfully!")
print("Final Shape:", df.shape)
# Outlier Detection using IQR
df["duration_value"] = pd.to_numeric(
    df["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
)

Q1 = df["duration_value"].quantile(0.25)
Q3 = df["duration_value"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df["duration_value"] < lower) |
    (df["duration_value"] > upper)
]

print("\nNumber of Outliers:", len(outliers))
# Save final cleaned dataset
df.to_csv("data/netflix_titles_cleaned.csv", index=False)

print("\nFinal cleaned dataset saved!")
print("Final Shape:", df.shape)