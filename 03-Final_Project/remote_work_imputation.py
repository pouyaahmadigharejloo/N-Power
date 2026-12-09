
import pandas as pd
import matplotlib.pyplot as plt

# Lab 9: Imputing Missing Values

# Load the dataset
file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/UDKAZw-kz18Yj8P6icf_qw/survey-data-duplicates.csv"

df = pd.read_csv(file_path)


# Display the first few rows
print("First five rows:")
print(df.head())


# Task 5: Find the value counts for RemoteWork

print("\nRemoteWork value counts:")
print(df["RemoteWork"].value_counts(dropna=False))


# Task 6: Identify the most frequent value in RemoteWork

most_frequent_remote_work = df["RemoteWork"].mode()[0]

print("\nMost frequent RemoteWork value:")
print(most_frequent_remote_work)


# Task 7: Impute missing RemoteWork values

missing_before = df["RemoteWork"].isnull().sum()

df["RemoteWork"] = df["RemoteWork"].fillna(
    most_frequent_remote_work
)

missing_after = df["RemoteWork"].isnull().sum()

print("\nMissing RemoteWork values before imputation:")
print(missing_before)

print("Missing RemoteWork values after imputation:")
print(missing_after)


# Task 8: Check compensation-related columns
# and describe their distributions

compensation_columns = [
    column for column in df.columns
    if "Comp" in column
]

print("\nCompensation-related columns:")
print(compensation_columns)

print("\nCompensation column distributions:")

for column in compensation_columns:
    print(f"\nDistribution of {column}:")
    print(df[column].describe())


# Visualize the distribution of yearly compensation

if "ConvertedCompYearly" in df.columns:
    df["ConvertedCompYearly"].dropna().plot(
        kind="hist",
        bins=30,
        figsize=(10, 6)
    )

    plt.title("Distribution of Yearly Compensation")
    plt.xlabel("Yearly Compensation")
    plt.ylabel("Number of Respondents")
    plt.tight_layout()
    plt.show()


# Save the updated dataset

df.to_csv("survey_data_lab9_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully.")
print("Final dataset shape:", df.shape)

print("\nLab 9 completed.")
