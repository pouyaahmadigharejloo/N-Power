import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

# Step 1: Download and Load the Dataset
# The CSV is loaded directly from the course URL.

file_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"

df = pd.read_csv(file_url)

print("\nFirst 5 rows:")
print(df.head())


# Step 2: Create a SQLite Database and Insert the Data

conn = sqlite3.connect("survey-data.sqlite")

df.to_sql("main", conn, if_exists="replace", index=False)


# Step 3: Verify the Data in the SQLite Database

QUERY = "SELECT * FROM main LIMIT 5"
df_check = pd.read_sql_query(QUERY, conn)

print("\nDatabase sample:")
print(df_check)


# Demo: Count the Number of Rows

QUERY = "SELECT COUNT(*) AS total_rows FROM main"
print(pd.read_sql_query(QUERY, conn))


# Demo: List All Tables

QUERY = """
SELECT name AS Table_Name
FROM sqlite_master
WHERE type = 'table'
"""
print(pd.read_sql_query(QUERY, conn))


# Demo: Group Data by Age

QUERY = """
SELECT Age, COUNT(*) AS count
FROM main
GROUP BY Age
ORDER BY Age
"""
print(pd.read_sql_query(QUERY, conn))


# Step 4: Visualizing the Distribution of Data
# Histogram of CompTotal (Total Compensation)

QUERY = """
SELECT CompTotal
FROM main
WHERE CompTotal IS NOT NULL
"""
comp_data = pd.read_sql_query(QUERY, conn)

comp_data["CompTotal"] = pd.to_numeric(
    comp_data["CompTotal"], errors="coerce"
)

plt.figure(figsize=(10, 6))
plt.hist(comp_data["CompTotal"].dropna(), bins=50)
plt.title("Distribution of Total Compensation")
plt.xlabel("CompTotal")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


# Step 5: Box Plot of Age

QUERY = """
SELECT Age
FROM main
WHERE Age IS NOT NULL
"""
age_data = pd.read_sql_query(QUERY, conn)

age_mapping = {
    "Under 18 years old": 17,
    "18-24 years old": 21,
    "25-34 years old": 29,
    "35-44 years old": 39,
    "45-54 years old": 49,
    "55-64 years old": 59,
    "65 years or older": 70
}

age_data["AgeNumeric"] = age_data["Age"].map(age_mapping)

plt.figure(figsize=(8, 6))
plt.boxplot(age_data["AgeNumeric"].dropna())
plt.title("Box Plot of Age")
plt.ylabel("Approximate Age")
plt.tight_layout()
plt.show()


# Step 6: Scatter Plot of Age and WorkExp

QUERY = """
SELECT Age, WorkExp
FROM main
WHERE Age IS NOT NULL AND WorkExp IS NOT NULL
"""
scatter_data = pd.read_sql_query(QUERY, conn)

scatter_data["AgeNumeric"] = scatter_data["Age"].map(age_mapping)
scatter_data["WorkExp"] = pd.to_numeric(
    scatter_data["WorkExp"], errors="coerce"
)

scatter_data = scatter_data.dropna(
    subset=["AgeNumeric", "WorkExp"]
)

plt.figure(figsize=(9, 6))
plt.scatter(
    scatter_data["AgeNumeric"],
    scatter_data["WorkExp"],
    alpha=0.3
)
plt.title("Age vs Work Experience")
plt.xlabel("Approximate Age")
plt.ylabel("Work Experience")
plt.tight_layout()
plt.show()


# Step 7: Bubble Plot of TimeSearching and Frustration
# Use Age as the bubble size.

QUERY = """
SELECT Age, TimeSearching, Frustration
FROM main
WHERE Age IS NOT NULL
"""
bubble_data = pd.read_sql_query(QUERY, conn)

bubble_data["AgeNumeric"] = bubble_data["Age"].map(age_mapping)

# Convert categorical responses to numeric positions for plotting.
bubble_data["TimeSearchingCode"] = pd.factorize(
    bubble_data["TimeSearching"]
)[0]

bubble_data["FrustrationCode"] = pd.factorize(
    bubble_data["Frustration"]
)[0]

bubble_data = bubble_data.dropna(subset=["AgeNumeric"])

plt.figure(figsize=(10, 6))
plt.scatter(
    bubble_data["TimeSearchingCode"],
    bubble_data["FrustrationCode"],
    s=bubble_data["AgeNumeric"] * 3,
    alpha=0.3
)
plt.title("Time Searching vs Frustration (Bubble Size: Age)")
plt.xlabel("Time Searching (category position)")
plt.ylabel("Frustration (category position)")
plt.tight_layout()
plt.show()


# Step 8: Pie Chart of Top 5 Desired Databases

QUERY = """
SELECT DatabaseWantToWorkWith
FROM main
WHERE DatabaseWantToWorkWith IS NOT NULL
"""
database_data = pd.read_sql_query(QUERY, conn)

database_counts = (
    database_data["DatabaseWantToWorkWith"]
    .str.split(";")
    .explode()
    .str.strip()
    .value_counts()
    .head(5)
)

plt.figure(figsize=(8, 8))
plt.pie(
    database_counts,
    labels=database_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Top 5 Desired Databases")
plt.tight_layout()
plt.show()


# Step 9: Stacked Chart of Median TimeSearching and TimeAnswering
# For respondents aged 30 to 35.

QUERY = """
SELECT Age, TimeSearching, TimeAnswering
FROM main
WHERE Age IS NOT NULL
"""
time_data = pd.read_sql_query(QUERY, conn)

time_data["AgeNumeric"] = time_data["Age"].map(age_mapping)

age_30_35 = time_data[
    time_data["AgeNumeric"].between(30, 35)
].copy()

# The time fields are categorical responses.
# Count their response categories rather than calculating medians.
time_summary = pd.DataFrame({
    "TimeSearching": age_30_35["TimeSearching"].value_counts(),
    "TimeAnswering": age_30_35["TimeAnswering"].value_counts()
}).fillna(0)

ax = time_summary.plot(kind="bar", stacked=True, figsize=(10, 6))
ax.set_title("Time Searching and Time Answering for Age 30-35")
ax.set_xlabel("Time Category")
ax.set_ylabel("Number of Responses")
ax.legend(title="Response Field")
plt.tight_layout()
plt.show()
plt.tight_layout()
plt.show()


# Step 10: Line Chart of Median CompTotal for Ages 45 to 60

QUERY = """
SELECT Age, CompTotal
FROM main
WHERE Age IS NOT NULL AND CompTotal IS NOT NULL
"""
line_data = pd.read_sql_query(QUERY, conn)

line_data["AgeNumeric"] = line_data["Age"].map(age_mapping)
line_data["CompTotal"] = pd.to_numeric(
    line_data["CompTotal"], errors="coerce"
)

age_45_60 = line_data[
    line_data["AgeNumeric"].between(45, 60)
]

median_by_age = age_45_60.groupby(
    "AgeNumeric"
)["CompTotal"].median()

plt.figure(figsize=(9, 6))
plt.plot(
    median_by_age.index,
    median_by_age.values,
    marker="o"
)
plt.title("Median Total Compensation for Ages 45 to 60")
plt.xlabel("Approximate Age")
plt.ylabel("Median CompTotal")
plt.tight_layout()
plt.show()


# Step 11: Horizontal Bar Chart Using MainBranch

QUERY = """
SELECT MainBranch, COUNT(*) AS respondent_count
FROM main
WHERE MainBranch IS NOT NULL
GROUP BY MainBranch
ORDER BY respondent_count DESC
"""
branch_data = pd.read_sql_query(QUERY, conn)

plt.figure(figsize=(10, 6))
plt.barh(
    branch_data["MainBranch"],
    branch_data["respondent_count"]
)
plt.title("Respondents by Main Branch")
plt.xlabel("Number of Respondents")
plt.ylabel("Main Branch")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()


# Close the Database Connection

conn.close()

print("\nLab 16 completed!")
