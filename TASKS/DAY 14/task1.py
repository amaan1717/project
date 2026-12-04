# Day 14 - Task 1: Extract Link Destinations Using BeautifulSoup

from bs4 import BeautifulSoup

html_menu = """
<ul class="nav-links">
    <li><a href="/home">Home</a></li>
    <li><a href="/about">About Us</a></li>
    <li><a href="/contact">Contact</a></li>
</ul>
"""

soup = BeautifulSoup(html_menu, "html.parser")

links = soup.find_all("a")

print("Link Destinations:")
print("------------------")

for link in links:
    print(link.get("href"))
