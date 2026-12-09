
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler, StandardScaler



# Import necessary libraries

# Load the Stack Overflow survey data
dataset_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"

df = pd.read_csv(dataset_url)

# Display the first few rows
print("First five rows:")
print(df.head())


# 1. Explore the dataset


print("\nDataset information:")
print(df.info())

print("\nDataset shape:")
print(df.shape)

print("\nMissing values in each column:")
print(df.isnull().sum())


# 2. Identify and remove duplicate rows


print("\nNumber of duplicate rows:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("Dataset shape after removing duplicates:")
print(df.shape)


# 3. Handle missing values


# Fill missing categorical values using the mode
categorical_columns = df.select_dtypes(
    include=["object", "category"]
).columns

for column in categorical_columns:
    if df[column].isnull().sum() > 0:
        mode_value = df[column].mode()

        if not mode_value.empty:
            df[column] = df[column].fillna(mode_value[0])

# Convert compensation to numeric
df["ConvertedCompYearly"] = pd.to_numeric(
    df["ConvertedCompYearly"], errors="coerce"
)

# Fill missing compensation values using the median
compensation_median = df["ConvertedCompYearly"].median()

df["ConvertedCompYearly"] = df[
    "ConvertedCompYearly"
].fillna(compensation_median)

print("\nMissing values after imputation:")
print(df[["ConvertedCompYearly"]].isnull().sum())


# 4. Encode categorical variables


# Encode Employment using numeric category codes
if "Employment" in df.columns:
    df["Employment_Encoded"] = pd.Categorical(
        df["Employment"]
    ).codes

    print("\nEmployment encoding:")
    print(
        df[["Employment", "Employment_Encoded"]]
        .drop_duplicates()
        .head(10)
    )


# 5. Normalize numerical data


# Apply Min-Max scaling
min_max_scaler = MinMaxScaler()

df["ConvertedCompYearly_MinMax"] = min_max_scaler.fit_transform(
    df[["ConvertedCompYearly"]]
)

# Apply Z-score normalization
standard_scaler = StandardScaler()

df["ConvertedCompYearly_Zscore"] = standard_scaler.fit_transform(
    df[["ConvertedCompYearly"]]
)

print("\nNormalized compensation data:")
print(
    df[
        [
            "ConvertedCompYearly",
            "ConvertedCompYearly_MinMax",
            "ConvertedCompYearly_Zscore"
        ]
    ].head()
)


# 6. Data Transformation


# 6.2 Log-transform the ConvertedCompYearly column to reduce skewness.

df["ConvertedCompYearly_Log"] = np.log1p(
    df["ConvertedCompYearly"]
)

print("\nLog-transformed compensation:")
print(df["ConvertedCompYearly_Log"].head())


# 7. Feature Engineering


# 7.1 Create a new column ExperienceLevel based on the YearsCodePro column:

def classify_experience(years):
    if pd.isna(years):
        return "Unknown"

    if years == "Less than 1 year":
        years = 0

    elif years == "More than 50 years":
        years = 51

    else:
        try:
            years = float(years)
        except (ValueError, TypeError):
            return "Unknown"

    if years <= 2:
        return "Beginner"
    elif years <= 5:
        return "Intermediate"
    elif years <= 10:
        return "Advanced"
    else:
        return "Expert"


df["ExperienceLevel"] = df["YearsCodePro"].apply(
    classify_experience
)

print("\nExperience level distribution:")
print(df["ExperienceLevel"].value_counts())


# 8. Visualize the log-transformed compensation


plt.figure(figsize=(10, 6))

plt.hist(
    df["ConvertedCompYearly_Log"],
    bins=30
)

plt.title("Log-Transformed Yearly Compensation")
plt.xlabel("Log of Yearly Compensation")
plt.ylabel("Number of Respondents")

plt.tight_layout()
plt.show()


# 9. Save the processed dataset


df.to_csv("survey_data_lab11_cleaned.csv", index=False)

print("\nFinal dataset shape:")
print(df.shape)

print("\nCleaned dataset saved successfully.")

print("\nLab 11 completed.")
