import requests

url = "https://jsonplaceholder.typicode.com/posts"

headers = {
    "Accept": "application/json",
    "User-Agent": "MyDataEngineeringProject/1.0"
}

params = {
    "userId": 2
}

response = requests.get(url, headers=headers, params=params)

print("Request URL:", response.url)
print("Status:", response.status_code)
print("Response Content Type:", response.headers.get("Content-Type"))

data = response.json()

for post in data:
    print(post["title"])

print(len(data))
