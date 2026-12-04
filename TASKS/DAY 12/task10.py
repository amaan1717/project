# Day 12 - Task 10: Fetch Todos from API

import requests

url = "https://jsonplaceholder.typicode.com/todos"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    todos = response.json()

    print("First 5 Todos:\n")

    for todo in todos[:5]:
        print("ID:", todo["id"])
        print("Title:", todo["title"])
        print("Completed:", todo["completed"])
        print("-" * 40)

except requests.exceptions.RequestException as error:
    print("API Request Error:", error)
