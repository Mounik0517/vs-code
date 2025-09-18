# HTTP requests example (requires 'requests' library)
import requests

try:
    response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
    if response.status_code == 200:
        print("Fetched data:", response.json())
    else:
        print("Request failed with status", response.status_code)
except Exception as e:
    print("Error:", e)
