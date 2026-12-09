# Print the mean age of the survey participants.

import pandas as pd

# Load the dataset directly from the URL
file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/VYPrOu0Vs3I0hKLLjiPGrA/survey-data-with-duplicate.csv"

df = pd.read_csv(file_path)

# Lab 5: Exploring the Dataset
# Print the mean age of the survey participants.

age_mapping = {
    "Under 18 years old": 17,
    "18-24 years old": 21,
    "25-34 years old": 29,
    "35-44 years old": 39,
    "45-54 years old": 49,
    "55-64 years old": 59,
    "65 years or older": 70
}

# Create a new numeric Age column
df["Age_numeric"] = df["Age"].map(age_mapping)

# Calculate and print the mean age
mean_age = df["Age_numeric"].mean()
print("Mean age of survey participants:", mean_age)

# Print the number of unique countries
unique_countries = df["Country"].nunique()
print("Number of unique countries:", unique_countries)