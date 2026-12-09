import os
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Download and load the dataset
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"
if not os.path.exists("survey-data.csv"):
    import urllib.request
    urllib.request.urlretrieve(url, "survey-data.csv")

df = pd.read_csv("survey-data.csv")

# Convert relevant columns to numeric
for col in ["ConvertedCompYearly", "JobSatPoints_6", "JobSatPoints_7"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Convert age groups to approximate numeric values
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

# Task 1.1: Histogram of ConvertedCompYearly
compensation = df["ConvertedCompYearly"].dropna()
compensation = compensation[compensation > 0]

plt.figure(figsize=(10, 6))
plt.hist(compensation, bins=30, edgecolor="black")
plt.title("Distribution of Yearly Compensation")
plt.xlabel("Yearly Compensation")
plt.ylabel("Number of Respondents")
plt.tight_layout()
plt.show()

# Task 1.2: Box plot of Age
age_values = df["Age_numeric"].dropna()

plt.figure(figsize=(8, 5))
plt.boxplot(age_values)
plt.title("Age Distribution")
plt.ylabel("Approximate Age")
plt.tight_layout()
plt.show()

# Task 2.1: Scatter plot of Age_numeric and ConvertedCompYearly
scatter_data = df.dropna(subset=["Age_numeric", "ConvertedCompYearly"])

plt.figure(figsize=(10, 6))
plt.scatter(
    scatter_data["Age_numeric"],
    scatter_data["ConvertedCompYearly"],
    alpha=0.4
)
plt.title("Age vs Yearly Compensation")
plt.xlabel("Approximate Age")
plt.ylabel("Yearly Compensation")
plt.tight_layout()
plt.show()

# Task 2.2: Bubble plot of compensation and job satisfaction
# Bubble size represents approximate age.
bubble_data = df.dropna(
    subset=["ConvertedCompYearly", "JobSatPoints_6", "Age_numeric"]
)

plt.figure(figsize=(10, 6))
plt.scatter(
    bubble_data["ConvertedCompYearly"],
    bubble_data["JobSatPoints_6"],
    s=bubble_data["Age_numeric"] * 3,
    alpha=0.4
)
plt.title("Compensation vs Job Satisfaction")
plt.xlabel("Yearly Compensation")
plt.ylabel("Job Satisfaction Points")
plt.tight_layout()
plt.show()

# Task 3.1: Horizontal bar chart of MainBranch distribution
main_branch_counts = df["MainBranch"].value_counts().head(10)

plt.figure(figsize=(10, 6))
main_branch_counts.sort_values().plot(kind="barh")
plt.title("Respondents by Main Professional Branch")
plt.xlabel("Number of Respondents")
plt.ylabel("Main Branch")
plt.tight_layout()
plt.show()

# Task 3.2: Vertical bar chart of top 5 desired programming languages
language_counts = (
    df["LanguageWantToWorkWith"].dropna()
    .astype(str).str.split(";").explode().str.strip()
    .value_counts().head(5)
)

plt.figure(figsize=(9, 5))
language_counts.plot(kind="bar")
plt.title("Top 5 Programming Languages Respondents Want to Work With")
plt.xlabel("Programming Language")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Task 3.3: Stacked bar chart of median JobSatPoints_6 and JobSatPoints_7 by age
age_data = df.dropna(subset=["Age"]).copy()
age_data["Age"] = pd.Categorical(
    age_data["Age"], categories=age_order, ordered=True
)

satisfaction_by_age = age_data.groupby("Age", observed=False)[
    ["JobSatPoints_6", "JobSatPoints_7"]
].median().dropna(how="all")

satisfaction_by_age.plot(kind="bar", stacked=True, figsize=(10, 6))
plt.title("Median Job Satisfaction Points by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Median Satisfaction Points")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Task 3.4: Bar chart of database popularity
database_counts = (
    df["DatabaseHaveWorkedWith"].dropna()
    .astype(str).str.split(";").explode().str.strip()
    .value_counts().head(10)
)

plt.figure(figsize=(10, 6))
database_counts.sort_values().plot(kind="barh")
plt.title("Most Commonly Used Databases")
plt.xlabel("Number of Respondents")
plt.ylabel("Database")
plt.tight_layout()
plt.show()

# Task 4.1: Grouped bar chart of median compensation by age group
# Compare the three most common employment categories.
employment_top = df["Employment"].dropna().value_counts().head(3).index
grouped_data = df[df["Employment"].isin(employment_top)].copy()

grouped_compensation = grouped_data.pivot_table(
    index="Age",
    columns="Employment",
    values="ConvertedCompYearly",
    aggfunc="median",
    observed=False
).reindex(age_order)

grouped_compensation.plot(kind="bar", figsize=(12, 6))
plt.title("Median Yearly Compensation by Age Group and Employment")
plt.xlabel("Age Group")
plt.ylabel("Median Yearly Compensation")
plt.xticks(rotation=45, ha="right")
plt.legend(title="Employment")
plt.tight_layout()
plt.show()

# Task 4.2: Bar chart of respondent count by country
country_counts = df["Country"].value_counts().head(10)

plt.figure(figsize=(10, 6))
country_counts.sort_values().plot(kind="barh")
plt.title("Top 10 Countries by Number of Respondents")
plt.xlabel("Number of Respondents")
plt.ylabel("Country")
plt.tight_layout()
plt.show()

print("Lab 24 completed.")
