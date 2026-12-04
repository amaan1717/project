# Day 14 - Task 5: Custom User-Agent Header

import requests

url = "https://httpbin.org/headers"

headers = {
    "User-Agent": "MyStudyBot/1.0"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    received_headers = data.get("headers", {})

    print("Server Response:")
    print(data)

    print("\nVerified User-Agent:")

    user_agent = received_headers.get("User-Agent")

    print(user_agent)

    if user_agent == "MyStudyBot/1.0":
        print("\nCustom User-Agent received successfully!")
    else:
        print("\nCustom User-Agent verification failed.")

except requests.exceptions.RequestException as error:
    print("Request Error:", error)
