import requests
import pandas as pd
import json
import openpyxl

api_url="https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/module%201/Accessing%20Data%20Using%20APIs/jobs.json"
response = requests.get(api_url) 
                                
if response.ok:             
    data = response.json()  
                           
def get_number_of_jobs_T(technology):
    number_of_jobs = 0
    for job in data:
        if technology.lower() in job["Key Skills"].lower():
            number_of_jobs += 1
    return technology, number_of_jobs

print(get_number_of_jobs_T("Python"))


def get_number_of_jobs_L(location):
    number_of_jobs = 0

    for job in data:
        if location.lower() == job["Location"].lower():
            number_of_jobs += 1

    return location, number_of_jobs

print(get_number_of_jobs_L("Los Angeles"))


# List of technologies
technologies = [
    "C", "C#", "C++", "Java", "JavaScript",
    "Python", "Scala", "Oracle", "SQL Server",
    "MySQL Server", "PostgreSQL", "MongoDB"
]

# Create Excel workbook
workbook = openpyxl.Workbook()
sheet = workbook.active

# Add column headers
sheet["A1"] = "Technology"
sheet["B1"] = "Number of Job Postings"

# Count jobs and write results
for row, technology in enumerate(technologies, start=2):
    technology_name, number = get_number_of_jobs_T(technology)

    sheet.cell(row=row, column=1, value=technology_name)
    sheet.cell(row=row, column=2, value=number)

# Save Excel file
workbook.save("job-postings.xlsx")

print("Excel file created successfully!")


# List of locations
locations = [
    "Los Angeles",
    "New York",
    "San Francisco",
    "Washington DC",
    "Seattle",
    "Austin",
    "Detroit"
]

# Create a new worksheet
sheet2 = workbook.create_sheet("Locations")

# Add headers
sheet2["A1"] = "Location"
sheet2["B1"] = "Number of Job Postings"

# Count jobs for each location
for row, location in enumerate(locations, start=2):
    location_name, number = get_number_of_jobs_L(location)

    sheet2.cell(row=row, column=1, value=location_name)
    sheet2.cell(row=row, column=2, value=number)

# Save Excel file
workbook.save("job-postings.xlsx")

print("Location results saved successfully!")