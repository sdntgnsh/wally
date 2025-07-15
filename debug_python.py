import os
import requests




def post_request(url, data):
    response = requests.post(url, json=data)
    return response.json()

url = "http://localhost:8000/recommendation"
data = {
    "items": ["dhniya", "pudina"]
}
response = post_request(url, data)
print(response)






