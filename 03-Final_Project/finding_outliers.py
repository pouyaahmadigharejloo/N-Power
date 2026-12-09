import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"

# Create the DataFrame
df = pd.read_csv(file_url)

# Display the top 10 records
print("\nSTEP 1: First 10 Records")
print(df.head(10))

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()


# Step 2: Plot the Distribution of Industry
# Explore how respondents are distributed across different industries.
# Plot a bar chart to visualize the distribution of respondents by industry.

print("\nSTEP 2: Industry Distribution")

industry_counts = df["Industry"].value_counts()

print(industry_counts)

plt.figure(figsize=(12, 6))
industry_counts.plot(kind="bar")

plt.title("Distribution of Respondents by Industry")
plt.xlabel("Industry")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# Step 3: Identify High Compensation Outliers
# Calculate mean, median, and standard deviation for ConvertedCompYearly.
# Identify values exceeding 3 standard deviations above the mean.

print("\nSTEP 3: High Compensation Outliers")

df["ConvertedCompYearly"] = pd.to_numeric(
    df["ConvertedCompYearly"],
    errors="coerce"
)

mean_compensation = df["ConvertedCompYearly"].mean()
median_compensation = df["ConvertedCompYearly"].median()
std_compensation = df["ConvertedCompYearly"].std()

threshold = mean_compensation + (3 * std_compensation)

print("Mean:", mean_compensation)
print("Median:", median_compensation)
print("Standard Deviation:", std_compensation)
print("3 Standard Deviations Threshold:", threshold)

high_outliers = df[
    df["ConvertedCompYearly"] > threshold
]

print("Number of high compensation outliers:", len(high_outliers))


# Step 4: Detect Outliers in Compensation
# Calculate the Interquartile Range (IQR).
# Determine the upper and lower bounds.
# Count and visualize outliers using a box plot.

print("\nSTEP 4: Detect Outliers Using IQR")

Q1 = df["ConvertedCompYearly"].quantile(0.25)
Q3 = df["ConvertedCompYearly"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - (1.5 * IQR)
upper_bound = Q3 + (1.5 * IQR)

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)

outliers = df[
    (df["ConvertedCompYearly"] < lower_bound) |
    (df["ConvertedCompYearly"] > upper_bound)
]

print("Number of outliers:", len(outliers))

plt.figure(figsize=(10, 6))
sns.boxplot(x=df["ConvertedCompYearly"])

plt.title("Box Plot of Yearly Compensation")
plt.xlabel("Yearly Compensation")
plt.tight_layout()
plt.show()


# Step 5: Remove Outliers and Create a New DataFrame
# Remove rows with outliers in ConvertedCompYearly.
# Validate the size of the new DataFrame.

df_no_outliers = df[
    (df["ConvertedCompYearly"] >= lower_bound) &
    (df["ConvertedCompYearly"] <= upper_bound)
].copy()

print("\nSTEP 5: Remove Outliers")

print("Original DataFrame size:", df.shape)
print("New DataFrame size:", df_no_outliers.shape)

print("Number of rows removed:", len(df) - len(df_no_outliers))


# Step 6: Correlation Analysis
# Map the Age column to approximate numeric values.
# Compute correlations between Age and other numerical columns.
# Visualize the correlation matrix.

print("\nSTEP 6: Correlation Analysis")

age_mapping = {
    "Under 18 years old": 17,
    "18-24 years old": 21,
    "25-34 years old": 29,
    "35-44 years old": 39,
    "45-54 years old": 49,
    "55-64 years old": 59,
    "65 years or older": 70
}

df_no_outliers["AgeNumeric"] = df_no_outliers["Age"].map(age_mapping)

numeric_data = df_no_outliers.select_dtypes(
    include="number"
).copy()

correlation_matrix = numeric_data.corr()

print("\nCorrelation Matrix:")
print(correlation_matrix)

plt.figure(figsize=(14, 10))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Matrix")
plt.tight_layout()
plt.show()


# Save the cleaned dataset
df_no_outliers.to_csv(
    "survey_data_lab14_cleaned.csv",
    index=False
)

print("\nLab 14 completed successfully!")
