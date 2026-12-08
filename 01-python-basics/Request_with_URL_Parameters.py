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


# Post Requests

# like a Get request, you can create a post is used to send data to the server. The data is sent in the request body, not in the URL.
url_post = 'http://httpbin.org/post'

# To make a POST request we use the post() function, the variable payload is passed to the parameter  data :


try:
    response = requests.post(url_post, data=payload)
    if response.status_code == 200:
        print("Response JSON:", response.json()) 
    else:
        print(f"HTTP Error: {response.status_code} - {response.reason}")
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")

    # Comparing the URL from the response object of the GET and POST request you see the POST request has no name or value pairs.
print("POST request URL:",response.url )
print("GET request URL:",r.url)


# You can compare the POST and GET request body, you see only the POST request has a body:
print("POST request body:",response.request.body)
print("GET request body:",r.request.body)

# You can view the form as well:
print(response.json()['form'])