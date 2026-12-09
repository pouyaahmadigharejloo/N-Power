import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import urllib.request
import os

# Step 1: Download the SQLite database

database_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/QR9YeprUYhOoLafzlLspAw/survey-results-public.sqlite"
database_file = "survey-data.sqlite"

if not os.path.exists(database_file):
    urllib.request.urlretrieve(database_url, database_file)

# Step 2: Connect to the SQLite database

conn = sqlite3.connect(database_file)

# Demo: Count rows in the table

QUERY = "SELECT COUNT(*) FROM main"
print("\nTotal rows:")
print(pd.read_sql_query(QUERY, conn))

# Demo: List all tables

QUERY = """
SELECT name AS Table_Name
FROM sqlite_master
WHERE type = 'table'
"""
print("\nDatabase tables:")
print(pd.read_sql_query(QUERY, conn))

# Demo: Group data by age

QUERY = """
SELECT Age, COUNT(*) AS count
FROM main
GROUP BY Age
ORDER BY Age
"""
print("\nRespondents by age:")
print(pd.read_sql_query(QUERY, conn))


# Step 1.1: Histogram of CompTotal
# Plot a histogram of total compensation.

QUERY = """
SELECT CompTotal
FROM main
WHERE CompTotal IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["CompTotal"] = pd.to_numeric(df["CompTotal"], errors="coerce")

plt.figure(figsize=(10, 6))
plt.hist(df["CompTotal"].dropna(), bins=50)
plt.title("Histogram of Total Compensation")
plt.xlabel("CompTotal")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


# Step 1.2: Histogram of YearsCodePro
# Analyze the distribution of professional coding experience.

QUERY = """
SELECT YearsCodePro
FROM main
WHERE YearsCodePro IS NOT NULL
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

plt.figure(figsize=(10, 6))
plt.hist(df["YearsCodeProNumeric"].dropna(), bins=30)
plt.title("Professional Coding Experience")
plt.xlabel("YearsCodePro")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


# Step 2.1: Histogram Comparison of CompTotal by Age Group
# Compare compensation across different age groups.

QUERY = """
SELECT Age, CompTotal
FROM main
WHERE Age IS NOT NULL AND CompTotal IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

age_mapping = {
    "Under 18 years old": 17,
    "18-24 years old": 21,
    "25-34 years old": 29,
    "35-44 years old": 39,
    "45-54 years old": 49,
    "55-64 years old": 59,
    "65 years or older": 70
}

df["AgeNumeric"] = df["Age"].map(age_mapping)
df["CompTotal"] = pd.to_numeric(df["CompTotal"], errors="coerce")

df = df.dropna(subset=["AgeNumeric", "CompTotal"])

plt.figure(figsize=(12, 6))

for age_group in sorted(df["AgeNumeric"].unique()):
    group_data = df[df["AgeNumeric"] == age_group]
    plt.hist(
        group_data["CompTotal"],
        bins=30,
        alpha=0.4,
        label=str(age_group)
    )

plt.title("Compensation Distribution by Age Group")
plt.xlabel("CompTotal")
plt.ylabel("Frequency")
plt.legend(title="Approximate Age")
plt.tight_layout()
plt.show()


# Step 2.2: Histogram of TimeSearching for Different Age Groups
# Explore time spent searching for information by age group.

QUERY = """
SELECT Age, TimeSearching
FROM main
WHERE Age IS NOT NULL AND TimeSearching IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["AgeNumeric"] = df["Age"].map(age_mapping)

plt.figure(figsize=(12, 6))

for age_group in sorted(df["AgeNumeric"].dropna().unique()):
    group_data = df[df["AgeNumeric"] == age_group]
    category_counts = group_data["TimeSearching"].value_counts()

    plt.plot(
        range(len(category_counts)),
        category_counts.values,
        marker="o",
        label=str(age_group)
    )

plt.title("Time Searching by Age Group")
plt.xlabel("Time Searching Category Position")
plt.ylabel("Number of Respondents")
plt.legend(title="Approximate Age")
plt.tight_layout()
plt.show()


# Step 3.1: Histogram of Most Desired Databases
# Visualize the top 5 desired databases.

QUERY = """
SELECT DatabaseWantToWorkWith
FROM main
WHERE DatabaseWantToWorkWith IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

database_counts = (
    df["DatabaseWantToWorkWith"]
    .str.split(";")
    .explode()
    .str.strip()
    .value_counts()
    .head(5)
)

plt.figure(figsize=(10, 6))
plt.bar(database_counts.index, database_counts.values)
plt.title("Top 5 Desired Databases")
plt.xlabel("Database")
plt.ylabel("Number of Responses")
plt.tight_layout()
plt.show()


# Step 3.2: Histogram of Preferred Work Locations
# Explore the distribution of RemoteWork.

QUERY = """
SELECT RemoteWork
FROM main
WHERE RemoteWork IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

remote_counts = df["RemoteWork"].value_counts()

plt.figure(figsize=(10, 6))
plt.bar(remote_counts.index, remote_counts.values)
plt.title("Distribution of Remote Work Arrangements")
plt.xlabel("Remote Work")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()


# Step 4.1: Histogram of CompTotal for Ages 45 to 60

QUERY = """
SELECT Age, CompTotal
FROM main
WHERE Age IS NOT NULL AND CompTotal IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["AgeNumeric"] = df["Age"].map(age_mapping)
df["CompTotal"] = pd.to_numeric(df["CompTotal"], errors="coerce")

age_data = df[
    df["AgeNumeric"].between(45, 60)
]["CompTotal"].dropna()

plt.figure(figsize=(10, 6))
plt.hist(age_data, bins=30)
plt.title("Total Compensation for Ages 45 to 60")
plt.xlabel("CompTotal")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


# Step 4.2: Histogram of Job Satisfaction by YearsCodePro
# Plot JobSat scores based on professional coding experience.

QUERY = """
SELECT YearsCodePro, JobSat
FROM main
WHERE YearsCodePro IS NOT NULL AND JobSat IS NOT NULL
"""
df = pd.read_sql_query(QUERY, conn)

df["YearsCodeProNumeric"] = pd.to_numeric(
    df["YearsCodePro"].replace(experience_mapping),
    errors="coerce"
)

df["JobSat"] = pd.to_numeric(df["JobSat"], errors="coerce")

df = df.dropna(subset=["YearsCodeProNumeric", "JobSat"])

plt.figure(figsize=(10, 6))
plt.hist(df["JobSat"], bins=20)
plt.title("Job Satisfaction Distribution by Professional Experience Sample")
plt.xlabel("Job Satisfaction")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


# Final Step: Close the Database Connection

conn.close()

print("\nLab 17 completed!")
