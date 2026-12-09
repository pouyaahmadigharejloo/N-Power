
import os
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Download and load the dataset
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"
if not os.path.exists("survey-data.csv"):
    import urllib.request
    urllib.request.urlretrieve(url, "survey-data.csv")

df = pd.read_csv("survey-data.csv")

# Prepare numeric columns
for col in ["JobSatPoints_6", "JobSatPoints_7", "ConvertedCompYearly"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Convert age groups to approximate numeric ages
age_map = {
    "Under 18 years old": 17,
    "18-24 years old": 21,
    "25-34 years old": 29,
    "35-44 years old": 39,
    "45-54 years old": 49,
    "55-64 years old": 59,
    "65 years or older": 70
}
age_order = list(age_map.keys())
df["Age_numeric"] = df["Age"].map(age_map)

# Helper: stacked chart from grouped numeric averages/medians
def stacked_numeric_chart(data, group_col, value_cols, title):
    summary = data.groupby(group_col)[value_cols].median()
    summary.plot(kind="bar", stacked=True, figsize=(11, 6))
    plt.title(title)
    plt.xlabel(group_col)
    plt.ylabel("Median value")
    plt.xticks(rotation=45, ha="right")
    plt.legend(title="Measure")
    plt.tight_layout()
    plt.show()

# Helper: count categories from a multi-select column
def explode_counts(data, column, group_col, top_n=8):
    temp = data[[group_col, column]].dropna().copy()
    temp[column] = temp[column].astype(str).str.split(";")
    temp = temp.explode(column)
    temp[column] = temp[column].str.strip()
    top_items = temp[column].value_counts().head(top_n).index
    temp = temp[temp[column].isin(top_items)]
    return pd.crosstab(temp[group_col], temp[column])

# Task 1.1: Median JobSatPoints_6 and JobSatPoints_7 by age group
age_data = df.dropna(subset=["Age"]).copy()
age_data["Age"] = pd.Categorical(age_data["Age"], categories=age_order, ordered=True)
stacked_numeric_chart(
    age_data, "Age", ["JobSatPoints_6", "JobSatPoints_7"],
    "Median Job Satisfaction Points by Age Group"
)

# Task 1.2: JobSatPoints_6 and JobSatPoints_7 by employment status
stacked_numeric_chart(
    df.dropna(subset=["Employment"]),
    "Employment", ["JobSatPoints_6", "JobSatPoints_7"],
    "Job Satisfaction Points by Employment Status"
)

# Task 2.1: Compensation and job satisfaction for respondents aged 30–35
# The dataset uses age bands, so use the 25–34 and 35–44 groups as an approximation.
age_30_35 = df[df["Age"].isin(["25-34 years old", "35-44 years old"])].copy()
age_30_35 = age_30_35.dropna(subset=["ConvertedCompYearly", "JobSatPoints_6"])

if not age_30_35.empty:
    values = age_30_35[["ConvertedCompYearly", "JobSatPoints_6"]].median()
    values.plot(kind="bar", stacked=True, figsize=(8, 5))
    plt.title("Median Compensation and Job Satisfaction for Approximate Ages 30–35")
    plt.ylabel("Median value")
    plt.tight_layout()
    plt.show()

# Task 2.2: Median compensation and job satisfaction across age groups
stacked_numeric_chart(
    age_data, "Age", ["ConvertedCompYearly", "JobSatPoints_6"],
    "Median Compensation and Job Satisfaction Across Age Groups"
)

# Task 3.1: Preferred databases by age group
database_chart = explode_counts(
    df.dropna(subset=["Age"]), "DatabaseWantToWorkWith", "Age", top_n=8
)
database_chart.plot(kind="bar", stacked=True, figsize=(12, 6))
plt.title("Preferred Databases by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Task 3.2: Employment type by job satisfaction
employment_sat = pd.crosstab(df["JobSat"], df["Employment"])
employment_sat = employment_sat.loc[employment_sat.sum(axis=1).sort_values(ascending=False).index]
employment_sat.plot(kind="bar", stacked=True, figsize=(12, 6))
plt.title("Employment Type by Job Satisfaction")
plt.xlabel("Job Satisfaction")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Task 4.1: Preferred programming languages by age group
language_chart = explode_counts(
    df.dropna(subset=["Age"]), "LanguageWantToWorkWith", "Age", top_n=8
)
language_chart.plot(kind="bar", stacked=True, figsize=(12, 6))
plt.title("Preferred Programming Languages by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Task 4.2: Technology adoption by employment type
technology_chart = explode_counts(
    df.dropna(subset=["Employment"]), "LanguageHaveWorkedWith", "Employment", top_n=8
)
technology_chart.plot(kind="bar", stacked=True, figsize=(12, 6))
plt.title("Programming Language Adoption by Employment Type")
plt.xlabel("Employment Type")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

print("Lab 22 completed.")
