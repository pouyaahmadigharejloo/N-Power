
# Install once in VS Code terminal:
# pip install pandas matplotlib

# LAB 21: PIE CHARTS

import os
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Download and load the dataset
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"
if not os.path.exists("survey-data.csv"):
    import urllib.request
    urllib.request.urlretrieve(url, "survey-data.csv")

df = pd.read_csv("survey-data.csv")

# Helper: find a column despite spaces or punctuation differences
def find_column(possible_names):
    normalize = lambda value: "".join(ch.lower() for ch in value if ch.isalnum())
    available = {normalize(col): col for col in df.columns}
    for name in possible_names:
        if normalize(name) in available:
            return available[normalize(name)]
    print("Column not found:", possible_names)
    return None

# Helper: count values in single-choice or semicolon-separated columns
def get_counts(column):
    if not column:
        return pd.Series(dtype="int64")
    return (
        df[column].dropna().astype(str).str.split(";")
        .explode().str.strip().value_counts()
    )

# Helper: draw a pie chart
def make_pie(column_names, title, top_n=5):
    column = find_column(column_names)
    if column is None:
        return

    counts = get_counts(column).head(top_n)
    if counts.empty:
        print("No data available for:", title)
        return

    plt.figure(figsize=(8, 8))
    plt.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title(title)
    plt.tight_layout()
    plt.show()

# Task 1.1: Top 5 databases respondents want to work with
make_pie(
    ["DatabaseWantToWorkWith"],
    "Top 5 Databases Respondents Want to Work With"
)

# Task 1.2: Top 5 developer roles
make_pie(
    ["DevType"],
    "Top 5 Developer Roles"
)

# Task 1.3: Operating systems used professionally
make_pie(
    ["OpSysProfessional use", "OpSysProfessional"],
    "Operating Systems Used for Professional Work",
    top_n=5
)

# Task 2.1: Top 5 programming languages respondents have worked with
make_pie(
    ["LanguageHaveWorkedWith"],
    "Top 5 Programming Languages Respondents Have Worked With"
)

# Task 2.2: Top collaboration tools used professionally
make_pie(
    ["NEWCollabToolsHaveWorkedWith"],
    "Top Collaboration Tools Used Professionally"
)

# Task 3.1: Top 5 most admired programming languages
make_pie(
    ["LanguageAdmired"],
    "Top 5 Most Admired Programming Languages"
)

# Task 3.2: Top 5 tools currently used for AI development
make_pie(
    ["AIToolCurrently Using", "AIToolCurrently"],
    "Top 5 Tools Currently Used for AI Development"
)

# Task 3.3: Top 5 preferred web frameworks
make_pie(
    ["WebframeWantToWorkWith"],
    "Top 5 Preferred Web Frameworks"
)

# Task 3.4: Top 5 most desired embedded technologies
make_pie(
    ["EmbeddedWantToWorkWith"],
    "Top 5 Most Desired Embedded Technologies"
)

print("Lab 21 completed.")
