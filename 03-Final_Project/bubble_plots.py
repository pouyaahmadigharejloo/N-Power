
# Install once in VS Code terminal:
# pip install pandas matplotlib

# LAB 20: BUBBLE PLOTS

import os
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Download and load the dataset
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"
if not os.path.exists("survey-data.csv"):
    import urllib.request
    urllib.request.urlretrieve(url, "survey-data.csv")

df = pd.read_csv("survey-data.csv")

# Helper: convert age categories to approximate numeric ages
age_map = {
    "Under 18 years old": 17,
    "18-24 years old": 21,
    "25-34 years old": 29,
    "35-44 years old": 39,
    "45-54 years old": 49,
    "55-64 years old": 59,
    "65 years or older": 70
}
df["Age_numeric"] = df["Age"].map(age_map)

# Helper: split multi-select columns and count responses
def split_counts(column):
    if column not in df.columns:
        print(f"Column not found: {column}")
        return pd.Series(dtype="int64")
    return (
        df[column].dropna().astype(str).str.split(";")
        .explode().str.strip().value_counts()
    )

# Helper: create bubble chart
def bubble_plot(data, x, y, size, title, xlabel, ylabel):
    data = data.dropna(subset=[x, y, size])
    if data.empty:
        print(f"No data available for: {title}")
        return
    sizes = data[size].clip(lower=1)
    plt.figure(figsize=(11, 6))
    plt.scatter(data[x], data[y], s=sizes * 3, alpha=0.5)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

# Task 1.1: Age vs participation frequency, bubble size = JobSat
# Use category codes for the categorical participation frequency.
participation = df[["Age_numeric", "SOPartFreq", "JobSat"]].dropna().copy()
participation["Participation_code"] = participation["SOPartFreq"].astype("category").cat.codes
participation["JobSat_code"] = participation["JobSat"].astype("category").cat.codes + 1
bubble_plot(
    participation, "Age_numeric", "Participation_code", "JobSat_code",
    "Age vs Frequency of Participation",
    "Age (approximate)", "Participation Frequency (category code)"
)

# Task 1.2: Compensation vs Job Satisfaction, bubble size = age
comp = df.copy()
comp["ConvertedCompYearly"] = pd.to_numeric(comp["ConvertedCompYearly"], errors="coerce")
comp["JobSat_numeric"] = pd.to_numeric(comp["JobSat"], errors="coerce")
bubble_plot(
    comp, "ConvertedCompYearly", "JobSat_numeric", "Age_numeric",
    "Yearly Compensation vs Job Satisfaction",
    "Yearly Compensation", "Job Satisfaction"
)

# Task 2.1: Programming languages by age group
languages = df[["Age", "LanguageHaveWorkedWith"]].dropna().copy()
languages["Language"] = languages["LanguageHaveWorkedWith"].astype(str).str.split(";")
languages = languages.explode("Language")
language_age = languages.groupby(["Age", "Language"]).size().reset_index(name="Frequency")
top_languages = split_counts("LanguageHaveWorkedWith").head(10).index
language_age = language_age[language_age["Language"].isin(top_languages)]
language_age["Age_numeric"] = language_age["Age"].map(age_map)
bubble_plot(
    language_age, "Age_numeric", "Language", "Frequency",
    "Programming Languages Used Across Age Groups",
    "Age (approximate)", "Programming Language"
)

# Task 2.2: Preferred databases vs job satisfaction, bubble size = respondent count
databases = df[["DatabaseWantToWorkWith", "JobSat"]].dropna().copy()
databases["Database"] = databases["DatabaseWantToWorkWith"].astype(str).str.split(";")
databases = databases.explode("Database")
database_counts = databases.groupby(["Database", "JobSat"]).size().reset_index(name="Frequency")
top_databases = split_counts("DatabaseWantToWorkWith").head(10).index
database_counts = database_counts[database_counts["Database"].isin(top_databases)]
database_counts["JobSat_code"] = database_counts["JobSat"].astype("category").cat.codes + 1
bubble_plot(
    database_counts, "Database", "JobSat_code", "Frequency",
    "Preferred Databases vs Job Satisfaction",
    "Database", "Job Satisfaction (category code)"
)

# Task 3.1: Compensation across developer roles, bubble size = job satisfaction
roles = df[["DevType", "ConvertedCompYearly", "JobSat"]].dropna().copy()
roles["ConvertedCompYearly"] = pd.to_numeric(roles["ConvertedCompYearly"], errors="coerce")
roles["Role"] = roles["DevType"].astype(str).str.split(";")
roles = roles.explode("Role")
top_roles = split_counts("DevType").head(10).index
roles = roles[roles["Role"].isin(top_roles)]
role_data = roles.groupby("Role").agg(
    Compensation=("ConvertedCompYearly", "median"),
    JobSatCount=("JobSat", "count")
).reset_index()
bubble_plot(
    role_data, "Role", "Compensation", "JobSatCount",
    "Median Compensation Across Developer Roles",
    "Developer Role", "Median Yearly Compensation"
)

# Task 3.2: Collaboration tools by age, bubble size = frequency
tools = df[["Age", "NEWCollabToolsHaveWorkedWith"]].dropna().copy()
tools["Tool"] = tools["NEWCollabToolsHaveWorkedWith"].astype(str).str.split(";")
tools = tools.explode("Tool")
tool_age = tools.groupby(["Age", "Tool"]).size().reset_index(name="Frequency")
top_tools = split_counts("NEWCollabToolsHaveWorkedWith").head(10).index
tool_age = tool_age[tool_age["Tool"].isin(top_tools)]
tool_age["Age_numeric"] = tool_age["Age"].map(age_map)
bubble_plot(
    tool_age, "Age_numeric", "Tool", "Frequency",
    "Collaboration Tools Across Age Groups",
    "Age (approximate)", "Collaboration Tool"
)

# Task 4.1: Preferred web frameworks vs job satisfaction
frameworks = df[["WebframeWantToWorkWith", "JobSat"]].dropna().copy()
frameworks["Framework"] = frameworks["WebframeWantToWorkWith"].astype(str).str.split(";")
frameworks = frameworks.explode("Framework")
framework_counts = frameworks.groupby(["Framework", "JobSat"]).size().reset_index(name="Frequency")
top_frameworks = split_counts("WebframeWantToWorkWith").head(10).index
framework_counts = framework_counts[framework_counts["Framework"].isin(top_frameworks)]
framework_counts["JobSat_code"] = framework_counts["JobSat"].astype("category").cat.codes + 1
bubble_plot(
    framework_counts, "Framework", "JobSat_code", "Frequency",
    "Preferred Web Frameworks vs Job Satisfaction",
    "Web Framework", "Job Satisfaction (category code)"
)

# Task 4.2: Admired technologies across countries
admired = df[["Country", "LanguageAdmired"]].dropna().copy()
top_countries = df["Country"].value_counts().head(8).index
top_languages = split_counts("LanguageAdmired").head(8).index
admired = admired[admired["Country"].isin(top_countries)]
admired["Language"] = admired["LanguageAdmired"].astype(str).str.split(";")
admired = admired.explode("Language")
admired = admired[admired["Language"].isin(top_languages)]
admired_counts = admired.groupby(["Country", "Language"]).size().reset_index(name="Frequency")
bubble_plot(
    admired_counts, "Country", "Language", "Frequency",
    "Admired Programming Languages Across Countries",
    "Country", "Admired Programming Language"
)

print("Lab 20 completed.")
