from bs4 import BeautifulSoup
import requests

response = requests.get("https://news.ycombinator.com/news")

yc_webpage = response.text

soup = BeautifulSoup(yc_webpage, "html.parser")

print(soup.find(name="a"))

#Link to BeautifulSoup Documentation: https://www.crummy.com/software/BeautifulSoup/bs4/doc/

# with open ("website.html") as file:
#     content = file.read()

# soup = BeautifulSoup(content, "html.parser")
# #print(soup.title)

# all_anchor_tags = soup.find_all(name="a")

# for tag in all_anchor_tags:
#     #print(tag.getText())
#     #print(tag.get("href"))

# heading = soup.find(name="h1", id="name")
# print(heading)

# section_heading = soup.find(name="h3", class_="heading")


# company_url = soup.select_one(selector="p a")#Uses CSS selectors here