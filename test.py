import os
import requests

messages = [
    {
      "role": "user",
      "content": "Where can i buy 43 inch samsung full hd tv form category Televisions & Home Entertainment i just want the location of it  "
    }
  ]

# Send POST request to localhost:8000
url = "http://localhost:8000/chat"
payload = {
    "messages": messages
}

try:
    response = requests.post(url, json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
except requests.exceptions.ConnectionError:
    print("Error: Could not connect to localhost:8000. Make sure your server is running.")
except requests.exceptions.RequestException as e:
    print(f"Request error: {e}")
except Exception as e:
    print(f"Error: {e}")

