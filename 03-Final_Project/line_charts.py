import os
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Download and load the dataset
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"
if not os.path.exists("survey-data.csv"):
    import urllib.request
    urllib.request.urlretrieve(url, "survey-data.csv")

df = pd.read_csv("survey-data.csv")

# Convert numeric columns
for col in ["ConvertedCompYearly", "JobSatPoints_6", "WorkExp"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Convert age categories to approximate numeric values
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

# Task 1.1: Median yearly compensation by age group
age_compensation = (
    df.groupby("Age", observed=False)["ConvertedCompYearly"]
    .median()
    .reindex(age_order)
    .dropna()
)

plt.figure(figsize=(10, 6))
plt.plot(age_compensation.index, age_compensation.values, marker="o")
plt.title("Median Yearly Compensation by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Median Yearly Compensation")
plt.xticks(rotation=45, ha="right")
plt.grid(True)
plt.tight_layout()
plt.show()

# Task 1.2: Median compensation for ages 25 to 45
age_range = df[df["Age_numeric"].between(25, 45)].copy()
age_range_comp = (
    age_range.groupby("Age_numeric")["ConvertedCompYearly"]
    .median()
    .dropna()
)

plt.figure(figsize=(10, 6))
plt.plot(age_range_comp.index, age_range_comp.values, marker="o")
plt.title("Median Yearly Compensation for Ages 25 to 45")
plt.xlabel("Approximate Age")
plt.ylabel("Median Yearly Compensation")
plt.grid(True)
plt.tight_layout()
plt.show()

# Prepare experience data
# Use WorkExp where available; otherwise convert YearsCodePro.
if "WorkExp" in df.columns:
    df["Experience_numeric"] = pd.to_numeric(df["WorkExp"], errors="coerce")
elif "YearsCodePro" in df.columns:
    df["Experience_numeric"] = pd.to_numeric(
        df["YearsCodePro"].replace({
            "Less than 1 year": 0.5,
            "More than 50 years": 51
        }),
        errors="coerce"
    )
else:
    df["Experience_numeric"] = pd.NA

# Group experience into whole-year levels
df["Experience_level"] = df["Experience_numeric"].round()

# Task 2.1: Job satisfaction by experience level
satisfaction_by_exp = (
    df.groupby("Experience_level")["JobSatPoints_6"]
    .mean()
    .dropna()
)
satisfaction_by_exp = satisfaction_by_exp[satisfaction_by_exp.index >= 0]

plt.figure(figsize=(10, 6))
plt.plot(satisfaction_by_exp.index, satisfaction_by_exp.values, marker="o")
plt.title("Job Satisfaction by Experience Level")
plt.xlabel("Years of Experience")
plt.ylabel("Average Job Satisfaction Points")
plt.grid(True)
plt.tight_layout()
plt.show()

# Task 3.1: Median compensation over experience level
compensation_by_exp = (
    df.groupby("Experience_level")["ConvertedCompYearly"]
    .median()
    .dropna()
)
compensation_by_exp = compensation_by_exp[compensation_by_exp.index >= 0]

plt.figure(figsize=(10, 6))
plt.plot(compensation_by_exp.index, compensation_by_exp.values, marker="o")
plt.title("Median Yearly Compensation Over Experience")
plt.xlabel("Years of Experience")
plt.ylabel("Median Yearly Compensation")
plt.grid(True)
plt.tight_layout()
plt.show()

# Task 3.2: Job satisfaction across experience levels
plt.figure(figsize=(10, 6))
plt.plot(satisfaction_by_exp.index, satisfaction_by_exp.values, marker="o")
plt.title("Job Satisfaction Across Experience Levels")
plt.xlabel("Years of Experience")
plt.ylabel("Average Job Satisfaction Points")
plt.grid(True)
plt.tight_layout()
plt.show()

print("Lab 23 completed.")
