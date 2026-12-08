import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the Dataset

# Define the URL of the dataset
file_path ="https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/UDKAZw-kz18Yj8P6icf_qw/survey-data-duplicates.csv"

# Load the dataset into a DataFrame
df = pd.read_csv(file_path)

# Display the first few rows to ensure it loaded correctly
print(df.head())



# 2. Explore the Dataset
# Task 1: Display basic information and summary statistics of the dataset
print("Dataset Information:")
print(df.info())
print("\nSummary Statistics:")
print(df.describe())



# 3. Finding Missing Values
# Task 2: Identify missing values for all columns.
print("Missing values in each column:")
print(df.isnull().sum())

# Task 3: Visualize missing values using a heatmap (Using seaborn library).
plt.figure(figsize=(12, 6))
sns.heatmap(df.isnull(), cbar=False, cmap='viridis')


# Task 4: Count the number of missing rows for a specific column (e.g., Employment)
print("Missing values in 'Employment' column:")
print(df['Employment'].isnull().sum())



# 4. Imputing Missing Values
# Task 5: Identify the most frequent (majority) value in a specific column (e.g., Employment).
most_frequent_value = df['Employment'].mode()[0]
print(f"The most frequent value in 'Employment' column is: {most_frequent_value}")

# Task 6: Impute missing values in the Employment column with the most frequent value.
df['Employment'].fillna(most_frequent_value, inplace=True)


# 5. Visualizing Imputed Data
# Task 7: Visualize the distribution of a column after imputation (e.g., Employment).
plt.figure(figsize=(10, 5))
sns.countplot(data=df, x='Employment', order=df['Employment'].value_counts().index)
plt.title("Distribution of Employment Status After Imputation")
plt.xlabel("Employment Status")
plt.ylabel("Count")
plt.show()