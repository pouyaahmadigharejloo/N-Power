import requests
import os

# Write the commands to download the txt file in the given link.

URL = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%205/data/Example1.txt"
path = os.path.join(os.getcwd(), 'example.txt')
r = requests.get(URL)
with open(path, 'wb') as f:
    f.write(r.content)
