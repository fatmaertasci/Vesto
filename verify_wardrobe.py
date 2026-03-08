import requests
import json

url = 'http://127.0.0.1:8000/api/v1/clothes/'

try:
    response = requests.get(url)
    if response.status_code == 200:
        clothes = response.json()
        print(f"Successfully fetched {len(clothes)} clothes.")
        for cloth in clothes:
            print(f"- ID: {cloth['id']}, Category: {cloth['category']}, URL: {cloth['image_url']}")
    else:
        print(f"Failed: {response.status_code} - {response.text}")

except Exception as e:
    print(f"Error: {e}")
