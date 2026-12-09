
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Step 2: Load the Dataset
# Load the dataset from the given URL.
# Display the first few rows.

file_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"

df = pd.read_csv(file_url)

print("\nSTEP 2: First 5 Rows")
print(df.head())

print("\nDataset Shape:")
print(df.shape)


# Step 3: Analyze and Visualize Compensation Distribution
# Plot the distribution and histogram for ConvertedCompYearly.

print("\nSTEP 3: Compensation Distribution")

df["ConvertedCompYearly"] = pd.to_numeric(
    df["ConvertedCompYearly"],
    errors="coerce"
)

print(df["ConvertedCompYearly"].describe())

plt.figure(figsize=(10, 6))

sns.histplot(
    df["ConvertedCompYearly"].dropna(),
    bins=50,
    kde=True
)

plt.title("Distribution of Yearly Compensation")
plt.xlabel("Yearly Compensation")
plt.ylabel("Number of Respondents")
plt.tight_layout()
plt.show()


# Step 4: Calculate Median Compensation for Full-Time Employees
# Filter the data to calculate the median compensation
# for respondents whose employment status is Employed, full-time.

print("\nSTEP 4: Median Compensation for Full-Time Employees")

full_time_employees = df[
    df["Employment"] == "Employed, full-time"
]

median_full_time = full_time_employees[
    "ConvertedCompYearly"
].median()

print("Number of full-time employees:", len(full_time_employees))
print("Median full-time compensation:", median_full_time)


# Step 5: Analyzing Compensation Range and Distribution by Country
# Use box plots to compare compensation distributions across countries.
# Identify variations and anomalies across countries.

print("\nSTEP 5: Compensation by Country")

country_counts = df["Country"].value_counts()

# Select the 10 countries with the most survey responses
top_countries = country_counts.head(10).index

country_data = df[
    df["Country"].isin(top_countries)
].copy()

plt.figure(figsize=(14, 7))

sns.boxplot(
    data=country_data,
    x="Country",
    y="ConvertedCompYearly"
)

plt.title("Yearly Compensation Distribution by Country")
plt.xlabel("Country")
plt.ylabel("Yearly Compensation")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# Step 6: Removing Outliers from the Dataset
# Create a new DataFrame by removing outliers
# from the ConvertedCompYearly column.

print("\nSTEP 6: Remove Compensation Outliers")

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

df_no_outliers = df[
    (df["ConvertedCompYearly"] >= lower_bound) &
    (df["ConvertedCompYearly"] <= upper_bound)
].copy()

print("Original DataFrame size:", df.shape)
print("New DataFrame size:", df_no_outliers.shape)
print("Rows removed:", len(df) - len(df_no_outliers))


# Step 7: Finding Correlations Between Key Variables
# Calculate correlations between ConvertedCompYearly,
# WorkExp, and JobSatPoints_1.
# Visualize these correlations with a heatmap.

print("\nSTEP 7: Correlation Between Key Variables")

correlation_columns = [
    "ConvertedCompYearly",
    "WorkExp",
    "JobSatPoints_1"
]

# Convert selected columns to numeric
for column in correlation_columns:
    df_no_outliers[column] = pd.to_numeric(
        df_no_outliers[column],
        errors="coerce"
    )

correlation_data = df_no_outliers[
    correlation_columns
].dropna()

correlation_matrix = correlation_data.corr()

print("\nCorrelation Matrix:")
print(correlation_matrix)

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Between Compensation, Work Experience and Job Satisfaction")
plt.tight_layout()
plt.show()


# Step 8: Scatter Plot for Correlations
# Create scatter plots to examine:
# ConvertedCompYearly vs WorkExp
# ConvertedCompYearly vs JobSatPoints_1

print("\nSTEP 8: Scatter Plots")

plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=correlation_data,
    x="WorkExp",
    y="ConvertedCompYearly",
    alpha=0.4
)

plt.title("Compensation vs Work Experience")
plt.xlabel("Work Experience")
plt.ylabel("Yearly Compensation")
plt.tight_layout()
plt.show()


plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=correlation_data,
    x="JobSatPoints_1",
    y="ConvertedCompYearly",
    alpha=0.4
)

plt.title("Compensation vs Job Satisfaction")
plt.xlabel("Job Satisfaction Points")
plt.ylabel("Yearly Compensation")
plt.tight_layout()
plt.show()


# Export the cleaned dataset
df_no_outliers.to_csv(
    "survey_data_lab15_cleaned.csv",
    index=False
)

print("\nLab 15 completed successfully!")
