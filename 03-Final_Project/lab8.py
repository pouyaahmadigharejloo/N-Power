
import pandas as pd
import matplotlib.pyplot as plt

# Lab 8: Imputing Missing Values and Visualizing Imputed Data

# Load the dataset
file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/UDKAZw-kz18Yj8P6icf_qw/survey-data-duplicates.csv"

df = pd.read_csv(file_path)


# Task 1: Display the first few rows

print("First five rows:")
print(df.head())


# Task 2: Identify missing values across all columns

missing_values = df.isnull().sum()

print("\nMissing values in each column:")
print(missing_values[missing_values > 0])


# Task 3: Quantify missing values in specific columns

print("\nMissing Employment values:")
print(df["Employment"].isnull().sum())

print("\nMissing ConvertedCompYearly values:")
print(df["ConvertedCompYearly"].isnull().sum())


# Task 5: Identify the most frequent value in Employment

most_frequent_employment = df["Employment"].mode()[0]

print("\nMost frequent Employment value:")
print(most_frequent_employment)


# Task 6: Impute missing Employment values

df["Employment"] = df["Employment"].fillna(
    most_frequent_employment
)

print("\nMissing Employment values after imputation:")
print(df["Employment"].isnull().sum())


# Task 7: Visualize Employment distribution after imputation

employment_counts = df["Employment"].value_counts()

employment_counts.plot(kind="bar", figsize=(10, 6))

plt.title("Employment Distribution After Imputation")
plt.xlabel("Employment Type")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.show()


# Save the cleaned dataset

df.to_csv("survey_data_lab8_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully.")
print("Final dataset shape:", df.shape)

print("\nLab 8 completed.")
