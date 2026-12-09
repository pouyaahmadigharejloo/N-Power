import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the Dataset

file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"

df = pd.read_csv(file_path)

print("\nFirst 5 rows:")
print(df.head())

print("Dataset shape:", df.shape)


# Convert Age to approximate numeric values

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

# Convert numerical columns

numeric_columns = [
    "ConvertedCompYearly",
    "JobSatPoints_6",
    "WorkExp"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")


# Task 1.1: Scatter Plot for Age vs Job Satisfaction
# Visualize Age and JobSatPoints_6.

print("\nTask 1.1: Age vs Job Satisfaction")

plot_data = df.dropna(
    subset=["AgeNumeric", "JobSatPoints_6"]
)

plt.figure(figsize=(9, 6))
plt.scatter(
    plot_data["AgeNumeric"],
    plot_data["JobSatPoints_6"],
    alpha=0.3
)
plt.title("Age vs Job Satisfaction")
plt.xlabel("Approximate Age")
plt.ylabel("Job Satisfaction Points")
plt.tight_layout()
plt.show()


# Task 1.2: Scatter Plot for Compensation vs Job Satisfaction

print("\nTask 1.2: Compensation vs Job Satisfaction")

plot_data = df.dropna(
    subset=["ConvertedCompYearly", "JobSatPoints_6"]
)

plt.figure(figsize=(9, 6))
plt.scatter(
    plot_data["ConvertedCompYearly"],
    plot_data["JobSatPoints_6"],
    alpha=0.3
)
plt.title("Yearly Compensation vs Job Satisfaction")
plt.xlabel("Yearly Compensation")
plt.ylabel("Job Satisfaction Points")
plt.tight_layout()
plt.show()


# Task 2.1: Scatter Plot with Trend Line for Age vs Job Satisfaction

print("\nTask 2.1: Age vs Job Satisfaction with Trend Line")

plot_data = df.dropna(
    subset=["AgeNumeric", "JobSatPoints_6"]
)

plt.figure(figsize=(9, 6))
sns.regplot(
    data=plot_data,
    x="AgeNumeric",
    y="JobSatPoints_6",
    scatter_kws={"alpha": 0.2},
    line_kws={"color": "red"}
)
plt.title("Age vs Job Satisfaction with Trend Line")
plt.xlabel("Approximate Age")
plt.ylabel("Job Satisfaction Points")
plt.tight_layout()
plt.show()


# Task 2.2: Scatter Plot for Age vs Work Experience

print("\nTask 2.2: Age vs Work Experience")

experience_mapping = {
    "Less than 1 year": 0.5,
    "More than 50 years": 51
}

df["YearsCodeProNumeric"] = pd.to_numeric(
    df["YearsCodePro"].replace(experience_mapping),
    errors="coerce"
)

plot_data = df.dropna(
    subset=["AgeNumeric", "YearsCodeProNumeric"]
)

plt.figure(figsize=(9, 6))
plt.scatter(
    plot_data["AgeNumeric"],
    plot_data["YearsCodeProNumeric"],
    alpha=0.3
)
plt.title("Age vs Professional Coding Experience")
plt.xlabel("Approximate Age")
plt.ylabel("Years of Professional Coding Experience")
plt.tight_layout()
plt.show()


# Task 3.1: Bubble Plot of Compensation vs Job Satisfaction
# Use Age as bubble size.

print("\nTask 3.1: Compensation vs Job Satisfaction Bubble Plot")

plot_data = df.dropna(
    subset=[
        "ConvertedCompYearly",
        "JobSatPoints_6",
        "AgeNumeric"
    ]
)

plt.figure(figsize=(10, 7))
plt.scatter(
    plot_data["ConvertedCompYearly"],
    plot_data["JobSatPoints_6"],
    s=plot_data["AgeNumeric"] * 3,
    alpha=0.3
)
plt.title("Compensation vs Job Satisfaction (Bubble Size: Age)")
plt.xlabel("Yearly Compensation")
plt.ylabel("Job Satisfaction Points")
plt.tight_layout()
plt.show()


# Task 3.2: Scatter Plot for Popular Programming Languages by Job Satisfaction

print("\nTask 3.2: Programming Languages vs Job Satisfaction")

language_data = df[
    ["LanguageHaveWorkedWith", "JobSatPoints_6"]
].dropna().copy()

language_data["Language"] = (
    language_data["LanguageHaveWorkedWith"]
    .str.split(";")
)

language_data = language_data.explode("Language")

language_summary = (
    language_data.groupby("Language")
    .agg(
        Respondents=("JobSatPoints_6", "count"),
        AverageSatisfaction=("JobSatPoints_6", "mean")
    )
    .sort_values("Respondents", ascending=False)
    .head(15)
    .reset_index()
)

plt.figure(figsize=(12, 6))
plt.scatter(
    language_summary["Respondents"],
    language_summary["AverageSatisfaction"],
    alpha=0.7
)

for _, row in language_summary.iterrows():
    plt.annotate(
        row["Language"],
        (row["Respondents"], row["AverageSatisfaction"])
    )

plt.title("Popular Programming Languages by Job Satisfaction")
plt.xlabel("Number of Respondents")
plt.ylabel("Average Job Satisfaction")
plt.tight_layout()
plt.show()


# Task 4.1: Scatter Plot for Compensation vs Job Satisfaction by Employment Type

print("\nTask 4.1: Compensation vs Job Satisfaction by Employment")

plot_data = df.dropna(
    subset=[
        "ConvertedCompYearly",
        "JobSatPoints_6",
        "Employment"
    ]
)

plt.figure(figsize=(12, 7))
sns.scatterplot(
    data=plot_data,
    x="ConvertedCompYearly",
    y="JobSatPoints_6",
    hue="Employment",
    alpha=0.5
)

plt.title("Compensation vs Job Satisfaction by Employment Type")
plt.xlabel("Yearly Compensation")
plt.ylabel("Job Satisfaction Points")
plt.legend(
    title="Employment",
    bbox_to_anchor=(1.05, 1),
    loc="upper left"
)
plt.tight_layout()
plt.show()


# Task 4.2: Scatter Plot for Work Experience vs Age Group by Country
# Use colors for countries and markers for age groups.

print("\nTask 4.2: Work Experience vs Age Group by Country")

plot_data = df.dropna(
    subset=[
        "YearsCodeProNumeric",
        "Age",
        "Country"
    ]
).copy()

top_countries = (
    plot_data["Country"]
    .value_counts()
    .head(5)
    .index
)

plot_data = plot_data[
    plot_data["Country"].isin(top_countries)
]

plt.figure(figsize=(12, 7))
sns.scatterplot(
    data=plot_data,
    x="AgeNumeric",
    y="YearsCodeProNumeric",
    hue="Country",
    style="Age",
    alpha=0.5
)

plt.title("Work Experience vs Age Group by Country")
plt.xlabel("Approximate Age")
plt.ylabel("Years of Professional Coding Experience")
plt.legend(
    bbox_to_anchor=(1.05, 1),
    loc="upper left"
)
plt.tight_layout()
plt.show()


print("\nLab 19 completed!")
