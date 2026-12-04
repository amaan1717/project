# Day 12 - Task 12: Fetch Post Details Using Function

import requests

def get_post_details(post_id):

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        print("API Request Error:", error)
        return None


post_id = 12

result = get_post_details(post_id)

print("Post ID:", post_id)
print("\nReturned Post Details:")
print(result)
