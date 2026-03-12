import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "llama2",
    "prompt": "Write a python script to print Hello World!",
    "stream": False
}

response = requests.post(url, json=data)
print(response.json()["response"])