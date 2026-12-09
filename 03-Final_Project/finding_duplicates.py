import pandas as pd

# Lab 6: Finding Duplicates

# Load the dataset directly from the URL
file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/VYPrOu0Vs3I0hKLLjiPGrA/survey-data-with-duplicate.csv"

df = pd.read_csv(file_path)

# Display the first few rows
print("First five rows:")
print(df.head())

# Display the original dataset dimensions
print("\nOriginal dataset shape:", df.shape)


# Task 1: Identify duplicate rows

duplicate_count = df.duplicated().sum()

print("\nNumber of duplicate rows:", duplicate_count)

# Display duplicate rows
duplicates = df[df.duplicated()]
print("\nFirst five duplicate rows:")
print(duplicates.head())


# Task 2: Check for duplicate ResponseId values

duplicate_ids = df["ResponseId"].duplicated().sum()

print("\nNumber of duplicate ResponseId values:", duplicate_ids)


# Task 3: Remove exact duplicate rows

df_cleaned = df.drop_duplicates()

print("\nDataset shape after removing duplicates:", df_cleaned.shape)

removed_count = len(df) - len(df_cleaned)

print("Number of rows removed:", removed_count)


# Task 4: Verify duplicate removal

remaining_duplicates = df_cleaned.duplicated().sum()

print("\nRemaining duplicate rows:", remaining_duplicates)


# Task 5: Documentation

print("\n--- Duplicate Removal Documentation ---")

print("""
1. Process of identifying and removing duplicates:

I used the duplicated() function in pandas to identify
exact duplicate rows across all columns. I then used
drop_duplicates() to remove repeated rows and checked
the dataset again to verify the removal.

2. Reasoning behind selecting columns:

I used all columns to identify exact duplicate records
because a duplicate should have the same values across
the entire row. I also checked ResponseId separately
because it is the respondent identifier. This helps
identify repeated IDs without automatically deleting
records that may contain different answers.
""")

print("\nLab 6 completed.")




# Lab 7: Handling Missing Values and Normalization

# Task 1: Fill missing Employment values using the most frequent value

most_frequent_employment = df_cleaned["Employment"].mode()[0]

df_cleaned["Employment"] = df_cleaned["Employment"].fillna(
    most_frequent_employment
)

print("\nMissing Employment values after imputation:")
print(df_cleaned["Employment"].isnull().sum())


# Task 2: Handle missing ConvertedCompYearly values

df_cleaned["ConvertedCompYearly"] = pd.to_numeric(
    df_cleaned["ConvertedCompYearly"], errors="coerce"
)

median_compensation = df_cleaned["ConvertedCompYearly"].median()

df_cleaned["ConvertedCompYearly"] = df_cleaned[
    "ConvertedCompYearly"
].fillna(median_compensation)

print("\nMissing ConvertedCompYearly values after imputation:")
print(df_cleaned["ConvertedCompYearly"].isnull().sum())


# Task 3: Normalize ConvertedCompYearly using Min-Max normalization

minimum = df_cleaned["ConvertedCompYearly"].min()
maximum = df_cleaned["ConvertedCompYearly"].max()

df_cleaned["ConvertedCompYearly_Normalized"] = (
    (df_cleaned["ConvertedCompYearly"] - minimum) / (maximum - minimum)
)

print("\nNormalized compensation:")
print(
    df_cleaned[
        ["ConvertedCompYearly", "ConvertedCompYearly_Normalized"]
    ].head()
)


# Task 4: Save the cleaned dataset

df_cleaned.to_csv("survey_data_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully.")
print("Final dataset shape:", df_cleaned.shape)

print("\nLab 7 completed.")
