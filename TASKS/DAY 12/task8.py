# Day 12 - Task 8: Handle HTTP 404 Error

import requests

url = "https://httpbin.org/status/404"

try:
    response = requests.get(url, timeout=10)

    print("Status Code:", response.status_code)

    if response.status_code == 200:
        print("Request Successful.")
    elif response.status_code == 404:
        print("Error: Requested resource was not found.")
    else:
        print("HTTP Error:", response.status_code)

except requests.exceptions.RequestException as error:
    print("Connection Error:", error)
