import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇

response = requests.get(URL)

movies = response.text

soup = BeautifulSoup(movies, "html.parser")

titles = soup.find_all(name="h3", class_="title")
title_list = []
for title in titles:
    title_list.insert(0, title.getText())

with open("movies.txt", mode="w", encoding="utf-8") as file:
    for title in title_list:
        file.write(f"{title}\n")
#print(soup.find_all(name="h3", class_="title")).getText()
