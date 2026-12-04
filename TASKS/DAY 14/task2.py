# Day 14 - Task 2: Live Website Scraping

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://example.com"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("h1")

    print("Main Title:")
    if title:
        print(title.get_text(strip=True))
    else:
        print("Title not found.")

    link = soup.find("a", href=True)

    print("\nDestination URL:")

    if link:
        destination = urljoin(url, link["href"])
        print(destination)
    else:
        print("No link found.")

except requests.exceptions.RequestException as error:
    print("Request Error:", error)
