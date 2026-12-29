import requests

url = "https://jsonplaceholder.typicode.com/invalid_endpoint"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()
    print(data)

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)

except requests.exceptions.RequestException as e:
    print("Request failed:", e)