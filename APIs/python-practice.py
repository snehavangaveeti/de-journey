import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
data = response.json()

print(type(data))
print(data[0])

print(data[0]["name"])

for user in data:
    print(user["name"], user["email"])