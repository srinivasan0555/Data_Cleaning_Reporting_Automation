import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

print("Original Dataset:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["City"] = df["City"].fillna("Unknown")
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

print("\nCleaned Dataset:")
print(df)

# Generate summary report
print("\nSummary Report:")
print(df.describe(include="all"))

# Save cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nCleaned dataset saved as 'cleaned_sales_data.csv'")