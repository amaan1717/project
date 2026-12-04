# Day 14 - Task 4: Multiple Requests with time.sleep()

import requests
import time

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]

for index, url in enumerate(urls):

    try:
        response = requests.get(url, timeout=15)

        print("URL:", url)
        print("Status Code:", response.status_code)
        print("-" * 40)

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)

    if index < len(urls) - 1:
        print("Waiting for 2 seconds...")
        time.sleep(2)
