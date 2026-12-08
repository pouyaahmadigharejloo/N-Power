import requests
import os 
from PIL import Image
from IPython.display import IFrame

url_get='http://httpbin.org/get'

# To create a Query string, add a dictionary. The keys are the parameter names and the values are the value of the Query string.
payload={"name":"Joseph","ID":"123"}
# Then passing the dictionary payload to the params parameter of the  get() function:
r=requests.get(url_get,params=payload)

# You can print out the URL and see the name and values.
print(r.url)

#There is no request body.
print("request body:", r.request.body)

# You can print out the status code.
print("status code:", r.status_code)

#You can view the response as text:
print("response text:", r.text)

# You can look at the 'Content-Type'.
print("Content-Type:", r.headers['Content-Type'])

# As the content 'Content-Type' is in the JSON format, you can use the method json(), it returns a Python dict:
print("response in JSON format:", r.json())

# The key args has the name and values:
print("args:", r.json()['args'])