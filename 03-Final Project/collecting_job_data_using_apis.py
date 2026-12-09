import requests
import pandas as pd
import json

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

get_number_of_jobs_T("Python")