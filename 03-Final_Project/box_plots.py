
# LAB 18: BOX PLOTS

# Install in VS Code terminal:
# pip install pandas matplotlib seaborn

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import urllib.request
import os

# Step 1: Download the Database File

database_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/QR9YeprUYhOoLafzlLspAw/survey-results-public.sqlite"
database_file = "survey-results-public.sqlite"

if not os.path.exists(database_file):
    urllib.request.urlretrieve(database_url, database_file)

# Step 2: Connect to the SQLite Database

conn = sqlite3.connect(database_file)

# Demo 1: Count the Number of Rows

QUERY = "SELECT COUNT(*) FROM main"
print(pd.read_sql_query(QUERY, conn))

# Demo 2: List All Tables

QUERY = """
SELECT name AS Table_Name
FROM sqlite_master
WHERE type = 'table'
"""
print(pd.read_sql_query(QUERY, conn))

# Demo 3: Group Data by Age

QUERY = """
SELECT Age, COUNT(*) AS count
FROM main
GROUP BY Age
ORDER BY Age
"""
print(pd.read_sql_query(QUERY, conn))


# Age mapping used in this lab

age_mapping = {
    "Under 18 years old": 17,
    "18-24 years old": 21,
    "25-34 years old": 29,
    "35-44 years old": 39,
    "45-54 years old": 49,
    "55-64 years old": 59,
    "65 years or older": 70
}


# Task 1.1: Box Plot of CompTotal
# Analyze the distribution and outliers in total compensation.

QUERY = """
SELECT CompTotal
FROM main
WHERE CompTotal IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["CompTotal"] = pd.to_numeric(df["CompTotal"], errors="coerce")

plt.figure(figsize=(10, 6))
sns.boxplot(x=df["CompTotal"].dropna())
plt.title("Box Plot of Total Compensation")
plt.xlabel("CompTotal")
plt.tight_layout()
plt.show()


# Task 1.2: Box Plot of Age
# Convert Age to numeric values and create a box plot.

QUERY = """
SELECT Age
FROM main
WHERE Age IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["AgeNumeric"] = df["Age"].map(age_mapping)

plt.figure(figsize=(8, 6))
sns.boxplot(x=df["AgeNumeric"].dropna())
plt.title("Box Plot of Age")
plt.xlabel("Approximate Age")
plt.tight_layout()
plt.show()


# Task 2.1: Box Plot of CompTotal Grouped by Age Groups

QUERY = """
SELECT Age, CompTotal
FROM main
WHERE Age IS NOT NULL AND CompTotal IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["AgeNumeric"] = df["Age"].map(age_mapping)
df["CompTotal"] = pd.to_numeric(df["CompTotal"], errors="coerce")

df = df.dropna(subset=["AgeNumeric", "CompTotal"])

plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x="AgeNumeric", y="CompTotal")
plt.title("Compensation by Age Group")
plt.xlabel("Approximate Age")
plt.ylabel("CompTotal")
plt.tight_layout()
plt.show()


# Task 2.2: Box Plot of CompTotal Grouped by Job Satisfaction

QUERY = """
SELECT JobSatPoints_6, CompTotal
FROM main
WHERE JobSatPoints_6 IS NOT NULL AND CompTotal IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["JobSatPoints_6"] = pd.to_numeric(
    df["JobSatPoints_6"], errors="coerce"
)
df["CompTotal"] = pd.to_numeric(df["CompTotal"], errors="coerce")

df = df.dropna()

plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x="JobSatPoints_6", y="CompTotal")
plt.title("Compensation by Job Satisfaction")
plt.xlabel("Job Satisfaction Points")
plt.ylabel("CompTotal")
plt.tight_layout()
plt.show()


# Task 3.1: Box Plot of ConvertedCompYearly for Top 5 Developer Types

QUERY = """
SELECT DevType, ConvertedCompYearly
FROM main
WHERE DevType IS NOT NULL AND ConvertedCompYearly IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["ConvertedCompYearly"] = pd.to_numeric(
    df["ConvertedCompYearly"], errors="coerce"
)

developer_types = (
    df["DevType"]
    .str.split(";")
    .explode()
    .str.strip()
    .value_counts()
    .head(5)
    .index
)

developer_data = []

for role in developer_types:
    role_rows = df[
        df["DevType"].str.contains(role, na=False)
    ].copy()
    role_rows["DeveloperType"] = role
    developer_data.append(role_rows)

developer_df = pd.concat(developer_data)

plt.figure(figsize=(12, 6))
sns.boxplot(
    data=developer_df,
    x="DeveloperType",
    y="ConvertedCompYearly"
)
plt.title("Yearly Compensation for Top 5 Developer Types")
plt.xlabel("Developer Type")
plt.ylabel("Yearly Compensation")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()


# Task 3.2: Box Plot of CompTotal for Top 5 Countries

QUERY = """
SELECT Country, CompTotal
FROM main
WHERE Country IS NOT NULL AND CompTotal IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["CompTotal"] = pd.to_numeric(df["CompTotal"], errors="coerce")

top_countries = df["Country"].value_counts().head(5).index

country_data = df[df["Country"].isin(top_countries)]

plt.figure(figsize=(12, 6))
sns.boxplot(
    data=country_data,
    x="Country",
    y="CompTotal"
)
plt.title("Total Compensation for Top 5 Countries")
plt.xlabel("Country")
plt.ylabel("CompTotal")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()


# Task 4.1: Box Plot of CompTotal Across Employment Types

QUERY = """
SELECT Employment, CompTotal
FROM main
WHERE Employment IS NOT NULL AND CompTotal IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["CompTotal"] = pd.to_numeric(df["CompTotal"], errors="coerce")

plt.figure(figsize=(14, 7))
sns.boxplot(
    data=df,
    x="Employment",
    y="CompTotal"
)
plt.title("Total Compensation Across Employment Types")
plt.xlabel("Employment")
plt.ylabel("CompTotal")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# Task 4.2: Box Plot of YearsCodePro by Job Satisfaction

QUERY = """
SELECT YearsCodePro, JobSatPoints_6
FROM main
WHERE YearsCodePro IS NOT NULL AND JobSatPoints_6 IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

experience_mapping = {
    "Less than 1 year": 0.5,
    "More than 50 years": 51
}

df["YearsCodeProNumeric"] = pd.to_numeric(
    df["YearsCodePro"].replace(experience_mapping),
    errors="coerce"
)

df["JobSatPoints_6"] = pd.to_numeric(
    df["JobSatPoints_6"], errors="coerce"
)

df = df.dropna()

plt.figure(figsize=(10, 6))
sns.boxplot(
    data=df,
    x="JobSatPoints_6",
    y="YearsCodeProNumeric"
)
plt.title("Professional Coding Experience by Job Satisfaction")
plt.xlabel("Job Satisfaction Points")
plt.ylabel("Years of Professional Coding Experience")
plt.tight_layout()
plt.show()


# Final Step: Close the Database Connection

conn.close()

print("\nLab 18 completed!")
