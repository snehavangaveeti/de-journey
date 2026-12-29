import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
data = response.json()

found = False

for user in data:
    if user["address"]["city"] == "Gwenborough":
        print(user["name"])
        found = True

if not found:
    print("No user found in Gwenborough")

print("Total users:", len(data))