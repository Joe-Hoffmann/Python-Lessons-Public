import requests
from bs4 import BeautifulSoup

URL = "https://www.amazon.com/dp/B075CYMYK6?ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6&th=1"
HEADERS = {
    "Accept-Language": "en-US,en;q=0.9", 
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36"
    }

response = requests.get(URL, headers=HEADERS)

webpage = response.text

soup = BeautifulSoup(webpage, "html.parser")

web_price = soup.find(class_="a-offscreen").getText()

price = float(web_price.replace("$", ""))

if price < 100.00:
    with open("BUY THE THING.txt", mode="w", encoding="utf-8") as file:
        file.write(f"The item is currently priced at {web_price} which is below the threshold!\n")