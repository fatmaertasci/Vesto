import requests
import os

# Create a dummy image
from PIL import Image
img = Image.new('RGB', (100, 100), color = 'red')
img.save('test_image.jpg')

url = 'http://192.168.0.104:8000/api/v1/clothes/upload'
files = {'file': ('test_image.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')}

try:
    response = requests.post(url, files=files)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
