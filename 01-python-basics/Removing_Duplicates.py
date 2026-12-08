import pandas as pd

# Define the URL of the dataset
file_path ="https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/UDKAZw-kz18Yj8P6icf_qw/survey-data-duplicates.csv"

# Load the dataset into a DataFrame
df = pd.read_csv(file_path)

# Display the first few rows to ensure it loaded correctly
print(df.head())

# Identifying Duplicate Rows

# Task 1: Identify Duplicate Rows

# Count the number of duplicate rows in the dataset.
# Display the first few duplicate rows to understand their structure.
duplicate_rows = df[df.duplicated()]
print(f"Number of duplicate rows: {len(duplicate_rows)}")
print(duplicate_rows.head())



# Removing Duplicate Rows
# Task 2: Remove Duplicates

# Remove duplicate rows from the dataset using the drop_duplicates() function.
# Verify the removal by counting the number of duplicate rows after removal .
df_cleaned = df.drop_duplicates()
print(f"Number of duplicate rows after removal: {len(df_cleaned[df_cleaned.duplicated()])}")


#  Handling Missing Values
# Task 3: Identify and Handle Missing Values

# Identify missing values for all columns in the dataset.
# Choose a column with significant missing values (e.g., EdLevel) and impute with the most frequent value.
print("Missing values per column:")
print(df.isnull().sum())
df['EdLevel'].fillna(df['EdLevel'].mode()[0], inplace=True)


# Normalizing Compensation Data
# Task 4: Normalize Compensation Data Using ConvertedCompYearly

# Use the ConvertedCompYearly column for compensation analysis as the normalized annual compensation is already provided.
# Check for missing values in ConvertedCompYearly and handle them if necessary.
print("Missing values in ConvertedCompYearly:")
print(df['ConvertedCompYearly'].isnull().sum())
df['ConvertedCompYearly'].fillna(df['ConvertedCompYearly'].median(), inplace=True)


# Summary and Next Steps
# In this lab, you focused on identifying and removing duplicate rows.

# You handled missing values by imputing the most frequent value in a chosen column.

# You used ConvertedCompYearly for compensation normalization and handled missing values.

# For further analysis, consider exploring other columns or visualizing the cleaned dataset.
print("Data cleaning completed. The dataset is now ready for further analysis.")