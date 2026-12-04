# Day 12 - Task 9: Website Online Checker

import requests

url = input("Enter Website URL: ").strip()

try:
    response = requests.get(url, timeout=10)

    print("Status Code:", response.status_code)

    if response.status_code == 200:
        print("Website is Online")
    else:
        print("Website is Offline")

except requests.exceptions.RequestException as error:
    print("Website is Offline")
    print("Error:", error)
