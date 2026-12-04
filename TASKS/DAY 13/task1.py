# Day 13 - Task 1: Extract Profile Information Using BeautifulSoup

from bs4 import BeautifulSoup

html_content = """
<div class="profile-card">
    <h2 id="name">Aman Gupta</h2>
    <p class="role">Software Engineer</p>
    <p class="location">Pune, India</p>
</div>
"""

soup = BeautifulSoup(html_content, "html.parser")

name = soup.find(id="name").text
role = soup.find(class_="role").text

print("Profile Information")
print("--------------------")
print("Name:", name)
print("Role:", role)\n