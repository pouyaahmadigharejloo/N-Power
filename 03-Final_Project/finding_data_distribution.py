
# Lab: Finding How The Data Is Distributed
# Exploratory Data Analysis (EDA)

# Step 1: Import Libraries and Load Data
# Install libraries in the VS Code terminal:
# pip install pandas matplotlib seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Stack Overflow survey dataset
data_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"

df = pd.read_csv(data_url)

# Display the first few rows of the dataset
print("\nSTEP 1: First 5 rows")
print(df.head())


# Step 2: Examine the Structure of the Data
# Display column names, data types, and summary information

print("\nSTEP 2: Dataset Structure")
print("Dataset shape:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nDataset information:")
df.info()

print("\nSummary statistics:")
print(df.describe(include="all"))


# Step 3: Handle Missing Data
# Identify missing values and handle them where necessary

print("\nSTEP 3: Missing Values")

missing_values = df.isnull().sum()
print(missing_values[missing_values > 0].sort_values(ascending=False))

# Preserve missing values as "Unknown" in a separate cleaned dataset.
# This avoids deleting rows or inventing responses.

df_cleaned = df.copy()

categorical_columns = [
    "Employment",
    "JobSat",
    "YearsCodePro",
    "RemoteWork",
    "EdLevel"
]

for column in categorical_columns:
    if column in df_cleaned.columns:
        df_cleaned[column] = df_cleaned[column].fillna("Unknown")

print("\nMissing values after handling:")
print(df_cleaned[categorical_columns].isnull().sum())


# Step 4: Analyze Key Columns
# Examine Employment, JobSat, and YearsCodePro.
# Calculate value counts for each column.

print("\nSTEP 4: Key Column Distributions")

for column in ["Employment", "JobSat", "YearsCodePro"]:
    print(f"\nValue counts for {column}:")
    print(df[column].value_counts(dropna=False))


# Step 5: Visualize Job Satisfaction (Focus on JobSat)
# Create a pie chart to visualize the distribution of JobSat.
# Interpret the chart by examining the largest categories.

print("\nSTEP 5: Job Satisfaction Visualization")

job_sat_counts = df["JobSat"].value_counts(dropna=False)

plt.figure(figsize=(9, 7))
plt.pie(
    job_sat_counts,
    labels=job_sat_counts.index.astype(str),
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Distribution of Job Satisfaction")
plt.tight_layout()
plt.show()

print("Interpretation:")
print("The pie chart shows the proportion of respondents in each job satisfaction category.")
print("The largest slice represents the most common response.")


# Step 6: Programming Languages Analysis
# Compare LanguageHaveWorkedWith and LanguageWantToWorkWith.
# Visualize the overlap and differences using a grouped bar chart.

print("\nSTEP 6: Programming Languages Analysis")

have_column = "LanguageHaveWorkedWith"
want_column = "LanguageWantToWorkWith"

if have_column in df.columns and want_column in df.columns:

    languages_have = (
        df[have_column]
        .dropna()
        .str.split(";")
        .explode()
        .str.strip()
    )

    languages_want = (
        df[want_column]
        .dropna()
        .str.split(";")
        .explode()
        .str.strip()
    )

    have_counts = languages_have.value_counts()
    want_counts = languages_want.value_counts()

    language_comparison = pd.DataFrame({
        "Have Worked With": have_counts,
        "Want to Work With": want_counts
    }).fillna(0)

    language_comparison = language_comparison.astype(int)

    top_languages = (
        language_comparison.sum(axis=1)
        .sort_values(ascending=False)
        .head(10)
        .index
    )

    language_comparison = language_comparison.loc[top_languages]

    print("\nTop 10 languages:")
    print(language_comparison)

    language_comparison.plot(
        kind="bar",
        figsize=(12, 6)
    )

    plt.title("Programming Languages: Current vs Desired")
    plt.xlabel("Programming Language")
    plt.ylabel("Number of Responses")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()


# Step 7: Analyze Remote Work Trends
# Visualize the distribution of RemoteWork by region using a heatmap.

print("\nSTEP 7: Remote Work Trends by Region")

if "RemoteWork" in df.columns and "Country" in df.columns:

    remote_country = pd.crosstab(
        df["Country"],
        df["RemoteWork"]
    )

    # Select the 10 countries with the most responses
    top_countries = remote_country.sum(axis=1).nlargest(10).index

    remote_country_top = remote_country.loc[top_countries]

    print("\nRemote work by country:")
    print(remote_country_top)

    plt.figure(figsize=(12, 7))
    sns.heatmap(
        remote_country_top,
        annot=True,
        fmt="d",
        cmap="Blues"
    )

    plt.title("Remote Work Distribution by Country (Top 10)")
    plt.xlabel("Remote Work Arrangement")
    plt.ylabel("Country")
    plt.tight_layout()
    plt.show()


# Step 8: Correlation between Job Satisfaction and Experience
# Analyze the correlation between JobSat and YearsCodePro.
# Calculate the Spearman correlation coefficient.

print("\nSTEP 8: Job Satisfaction and Professional Experience")

# Convert YearsCodePro into numeric values.
# "Less than 1 year" is represented as 0.5.
# "More than 50 years" is represented as 51.

years_numeric = df["YearsCodePro"].replace({
    "Less than 1 year": "0.5",
    "More than 50 years": "51"
})

years_numeric = pd.to_numeric(years_numeric, errors="coerce")

# Convert JobSat to numeric values where possible.
job_sat_numeric = pd.to_numeric(df["JobSat"], errors="coerce")

correlation_data = pd.DataFrame({
    "YearsCodePro": years_numeric,
    "JobSat": job_sat_numeric
}).dropna()

if len(correlation_data) > 1:

    correlation = correlation_data["YearsCodePro"].corr(
        correlation_data["JobSat"],
        method="spearman"
    )

    print("Spearman correlation:", correlation)

    plt.figure(figsize=(9, 6))
    plt.scatter(
        correlation_data["YearsCodePro"],
        correlation_data["JobSat"],
        alpha=0.3
    )

    plt.title("Job Satisfaction vs Professional Coding Experience")
    plt.xlabel("Years of Professional Coding Experience")
    plt.ylabel("Job Satisfaction")
    plt.tight_layout()
    plt.show()

else:
    print("Not enough numeric data to calculate correlation.")


# Step 9: Cross-tabulation Analysis (Employment vs Education Level)
# Create a cross-tabulation using pd.crosstab().
# Visualize it with a stacked bar plot.

print("\nSTEP 9: Employment vs Education Level")

employment_education = pd.crosstab(
    df["Employment"],
    df["EdLevel"]
)

print("\nCross-tabulation:")
print(employment_education)

employment_education.plot(
    kind="bar",
    stacked=True,
    figsize=(14, 7)
)

plt.title("Employment Status by Education Level")
plt.xlabel("Employment Status")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.legend(
    title="Education Level",
    bbox_to_anchor=(1.05, 1),
    loc="upper left"
)
plt.tight_layout()
plt.show()


# Step 10: Export Cleaned Data
# Save the cleaned dataset to a new CSV file.

output_file = "survey_data_lab12_cleaned.csv"

df_cleaned.to_csv(output_file, index=False)

print("\nSTEP 10: Export Completed")
print("Cleaned dataset saved as:", output_file)

print("\nLab completed successfully!")
