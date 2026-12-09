
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Lab 10: Normalizing Data

# Load the dataset
file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/UDKAZw-kz18Yj8P6icf_qw/survey-data-duplicates.csv"

df = pd.read_csv(file_path)

# Display the first five rows
print("First five rows:")
print(df.head())


# Task 1: Identify and remove duplicate rows

print("\nOriginal dataset shape:", df.shape)

df = df.drop_duplicates()

print("Dataset shape after removing duplicates:", df.shape)


# Task 2: Check missing compensation values

print("\nMissing compensation values:")
print(df["ConvertedCompYearly"].isnull().sum())


# Task 3: Impute missing compensation values using the median

df["ConvertedCompYearly"] = pd.to_numeric(
    df["ConvertedCompYearly"], errors="coerce"
)

median_compensation = df["ConvertedCompYearly"].median()

df["ConvertedCompYearly"] = df[
    "ConvertedCompYearly"
].fillna(median_compensation)

print("\nMissing compensation values after imputation:")
print(df["ConvertedCompYearly"].isnull().sum())


# Task 4: Apply Min-Max normalization

min_max_scaler = MinMaxScaler()

df["ConvertedCompYearly_MinMax"] = min_max_scaler.fit_transform(
    df[["ConvertedCompYearly"]]
)

print("\nMin-Max normalized values:")
print(df[["ConvertedCompYearly", "ConvertedCompYearly_MinMax"]].head())


# Task 5: Apply Z-score normalization

zscore_scaler = StandardScaler()

df["ConvertedCompYearly_Zscore"] = zscore_scaler.fit_transform(
    df[["ConvertedCompYearly"]]
)

print("\nZ-score normalized values:")
print(df[["ConvertedCompYearly", "ConvertedCompYearly_Zscore"]].head())


# Task 6: Display statistics of normalized columns

print("\nNormalization statistics:")
print(
    df[
        [
            "ConvertedCompYearly",
            "ConvertedCompYearly_MinMax",
            "ConvertedCompYearly_Zscore"
        ]
    ].describe()
)


# Task 7: Visualize the distribution of original and normalized compensation

columns_to_plot = [
    "ConvertedCompYearly",
    "ConvertedCompYearly_MinMax",
    "ConvertedCompYearly_Zscore"
]

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

for ax, column in zip(axes, columns_to_plot):
    ax.hist(df[column], bins=30)
    ax.set_title(column)
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")

plt.suptitle("Comparison of Compensation Distributions")
plt.tight_layout()
plt.show()


# Save the cleaned and normalized dataset

df.to_csv("survey_data_normalized.csv", index=False)

print("\nNormalized dataset saved successfully.")
print("Final dataset shape:", df.shape)

print("\nLab 10 completed.")
