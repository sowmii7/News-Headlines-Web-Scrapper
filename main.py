import requests
from bs4 import BeautifulSoup
import os


url = "https://www.bbc.com/future/tags/india"
response = requests.get(url)
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, 'html.parser')
# print(soup.prettify())

h2_tags = soup.find_all(name = "h2")

headings = []

for heading in h2_tags:
    headings.append(heading.getText())

print(os.path.abspath("headlines.txt"))

with open("headlines.txt", mode = "w", encoding="utf-8") as f:
    for heading in headings:
        f.write(heading + "\n")


print(headings)

