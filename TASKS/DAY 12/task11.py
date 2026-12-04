# Day 12 - Task 11: Fetch User Details from API

import requests

url = "https://jsonplaceholder.typicode.com/users/5"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    user = response.json()

    print("User Details")
    print("-" * 30)

    print("User Name:", user["name"])
    print("Company Name:", user["company"]["name"])

except requests.exceptions.RequestException as error:
    print("API Request Error:", error)

except (KeyError, TypeError):
    print("Error: Required user details are missing.")
