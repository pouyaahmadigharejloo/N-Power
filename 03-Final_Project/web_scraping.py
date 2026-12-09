
# Import the required libraries

import requests
from bs4 import BeautifulSoup
import pandas as pd


# Download the webpage at the URL

url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/datasets/Programming_Languages.html"

response = requests.get(url)
response.raise_for_status()

data = response.text



# Create a soup object


soup = BeautifulSoup(data, "html.parser")



# Scrape the Language name and annual average salary


table = soup.find("table")

languages = []

for row in table.find_all("tr"):
    columns = row.find_all("td")

    if len(columns) >= 4:
        language = columns[1].get_text(strip=True)
        salary = columns[3].get_text(strip=True)

        languages.append({
            "Language": language,
            "Average Annual Salary": salary
        })

df = pd.DataFrame(languages)

print(df)


# Save the scraped data into a file named
# popular-languages.csv


df.to_csv("popular-languages.csv", index=False)

print("\nData saved successfully to popular-languages.csv")
