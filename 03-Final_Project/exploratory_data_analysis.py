import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option("display.max_columns", None)
sns.set_theme(style="whitegrid")


# Step 2: Load and Preview the Dataset

data_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"

df = pd.read_csv(data_url)

print("\nSTEP 2: DATASET PREVIEW")
print(df.head())
print("Dataset shape:", df.shape)


# Step 3: Handling Missing Data
# Identify and manage missing values in Employment, JobSat, and RemoteWork.

print("\nSTEP 3: MISSING DATA")

critical_columns = ["Employment", "JobSat", "RemoteWork"]

for column in critical_columns:
    print(f"\nMissing values in {column}: {df[column].isna().sum()}")

    mode_value = df[column].mode()

    if not mode_value.empty:
        df[column] = df[column].fillna(mode_value[0])

    print(f"Missing after handling: {df[column].isna().sum()}")


# Step 4: Analysis of Experience and Job Satisfaction
# Analyze YearsCodePro and JobSat.
# Create experience ranges and calculate median satisfaction.

print("\nSTEP 4: EXPERIENCE AND JOB SATISFACTION")

def convert_experience(value):
    if pd.isna(value):
        return None

    value = str(value).strip()

    if value == "Less than 1 year":
        return 0.5
    if value == "More than 50 years":
        return 51

    try:
        return float(value)
    except ValueError:
        return None


df["YearsCodePro_Numeric"] = df["YearsCodePro"].apply(
    convert_experience
)

df["JobSat_Numeric"] = pd.to_numeric(
    df["JobSat"], errors="coerce"
)

experience_bins = [0, 5, 10, 20, float("inf")]
experience_labels = ["0-5", "5-10", "10-20", ">20"]

df["ExperienceRange"] = pd.cut(
    df["YearsCodePro_Numeric"],
    bins=experience_bins,
    labels=experience_labels,
    include_lowest=True
)

median_satisfaction = df.groupby(
    "ExperienceRange", observed=False
)["JobSat_Numeric"].median()

print("\nMedian Job Satisfaction by Experience:")
print(median_satisfaction)

median_satisfaction.plot(kind="bar", figsize=(9, 5))
plt.title("Median Job Satisfaction by Experience")
plt.xlabel("Years of Professional Coding Experience")
plt.ylabel("Median Job Satisfaction")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Step 5: Visualize Job Satisfaction
# Use a count plot to show the distribution of JobSat values.

print("\nSTEP 5: JOB SATISFACTION DISTRIBUTION")

plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="JobSat",
    order=df["JobSat"].value_counts().index
)

plt.title("Distribution of Job Satisfaction")
plt.xlabel("Job Satisfaction")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()


# Step 6: Analyzing Remote Work Preferences by Job Role
# Analyze RemoteWork and Employment using count plots and cross-tabulation.

print("\nSTEP 6: REMOTE WORK ANALYSIS")

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="RemoteWork",
    order=df["RemoteWork"].value_counts().index
)

plt.title("Distribution of Remote Work Preferences")
plt.xlabel("Remote Work Arrangement")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()

remote_employment_table = pd.crosstab(
    df["Employment"],
    df["RemoteWork"]
)

print("\nRemote Work by Employment Type:")
print(remote_employment_table)

plt.figure(figsize=(12, 7))
sns.heatmap(remote_employment_table, annot=True, fmt="d", cmap="Blues")
plt.title("Remote Work by Employment Type")
plt.xlabel("Remote Work")
plt.ylabel("Employment Type")
plt.tight_layout()
plt.show()


# Step 7: Analyzing Programming Language Trends by Region
# Compare programming language usage across countries.

print("\nSTEP 7: PROGRAMMING LANGUAGES BY REGION")

language_data = df[
    ["Country", "LanguageHaveWorkedWith"]
].dropna().copy()

language_data["Language"] = language_data[
    "LanguageHaveWorkedWith"
].str.split(";")

language_data = language_data.explode("Language")
language_data["Language"] = language_data["Language"].str.strip()

top_countries = df["Country"].value_counts().head(10).index

regional_languages = language_data[
    language_data["Country"].isin(top_countries)
]

top_languages = regional_languages["Language"].value_counts().head(5).index

language_country_table = pd.crosstab(
    regional_languages["Country"],
    regional_languages["Language"]
)

language_country_table = language_country_table[top_languages]

print("\nProgramming Language Usage by Country:")
print(language_country_table)

plt.figure(figsize=(12, 7))
sns.heatmap(language_country_table, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Top Programming Languages by Country")
plt.xlabel("Programming Language")
plt.ylabel("Country")
plt.tight_layout()
plt.show()


# Step 8: Correlation Between Experience and Satisfaction
# Examine YearsCodePro and JobSatPoints_1 using a scatter plot.

print("\nSTEP 8: EXPERIENCE AND SATISFACTION CORRELATION")

df["JobSatPoints_1"] = pd.to_numeric(
    df["JobSatPoints_1"], errors="coerce"
)

correlation_data = df[
    ["YearsCodePro_Numeric", "JobSatPoints_1"]
].dropna()

correlation = correlation_data[
    "YearsCodePro_Numeric"
].corr(correlation_data["JobSatPoints_1"])

print("Correlation:", correlation)

plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=correlation_data,
    x="YearsCodePro_Numeric",
    y="JobSatPoints_1",
    alpha=0.4
)

plt.title("Experience vs Job Satisfaction Points")
plt.xlabel("Professional Coding Experience (Years)")
plt.ylabel("Job Satisfaction Points")
plt.tight_layout()
plt.show()


# Step 9: Educational Background and Employment Type
# Explore EdLevel and Employment using cross-tabulation and visualization.

print("\nSTEP 9: EDUCATION AND EMPLOYMENT TYPE")

education_employment_table = pd.crosstab(
    df["EdLevel"],
    df["Employment"]
)

print("\nEducation Level by Employment Type:")
print(education_employment_table)

plt.figure(figsize=(14, 8))
sns.heatmap(
    education_employment_table,
    annot=True,
    fmt="d",
    cmap="YlOrBr"
)

plt.title("Education Level by Employment Type")
plt.xlabel("Employment Type")
plt.ylabel("Education Level")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# Step 10: Save the Cleaned and Analyzed Dataset

output_file = "survey_data_lab12_analyzed.csv"

df.to_csv(output_file, index=False)

print("\nSTEP 10: SAVE DATASET")
print(f"Dataset saved successfully as {output_file}")
print("Final dataset shape:", df.shape)

print("\nLab 12 completed.")
