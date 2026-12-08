import requests
import os
from PIL import Image
from IPython.display import IFrame

url = 'https://www.ibm.com/'
r = requests.get(url)

# You can view the status code using the attribute status_code
print(r.status_code)

# Check the requests headder :
print(r.request.headers)

# Check the requests body : (Its mostly none becuase we are not sending any data to the server)
print("Request Body: ", r.request.body)

# This is response Header which is sent by the server to the client. It contains information about the server and the response.
header = r.headers
print("Response Headers: ", header)

# You can get specific header by using the key of the header.
print(header['date'])

# To get the content type of the response, you can use the following code:
print("Content Type: ", header['Content-Type'])
# youcan also check the encoding of the response using the following code:
print("Encoding: ", r.encoding)

# check the frist 100 characters of the response content using the following code:
print("Response Content: ", r.content[0:100])

# Get the text of the response using the following code:
print("Response Text: ", r.text)


# You can load other types of data for non-text requests, like images. Consider the URL of the following image:
# Use single quotation marks for defining string
url2='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/IDSNlogo.png'
# You can make a get request:
r2 = requests.get(url2)
print(r2)

# Take a look to response header 
print("Response Headers: ", r2.headers)

# Check the content type of the response, you can use the following code:
print("Content Type: ", r2.headers['Content-Type'])

# An image is a response object that contains the image as a bytes-like object. As a result, we must save it using a file object. First, you specify the file path and name
path=os.path.join(os.getcwd(),'image.png')
# You save the file, in order to access the body of the response we use the attribute content then save it using the open function and write method:
with open(path,'wb') as f:
    f.write(r2.content)
    Image.open(path)