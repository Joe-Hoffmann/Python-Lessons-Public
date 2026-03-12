import time
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium import webdriver

def formatted_title(title):
    minor_words = ["a","an","the","and","but","or","of","nor","yet","so","in","on","at","by"]
    words = title.split()
    formatted_words = []
    for word in words:
        if word.lower() in minor_words:
            formatted_words.append(word.lower())
        else:
            formatted_words.append(word)
    new_title = " ".join(formatted_words)
    return new_title

URL = "https://www.humblebundle.com/games"
game_to_check = input("What game franchise would you like to search for?: ").title()
game_to_check = formatted_title(game_to_check)

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(URL)

time.sleep(5)

loaded_page = driver.page_source

soup = BeautifulSoup(loaded_page, 'html.parser')

bundles = []
for bundle in soup.find_all(class_="name"):
    bundles.append(bundle.get_text(strip=True))

check_bundle = False
for bundle in bundles:
    if game_to_check in str(bundle):
        web_check = game_to_check.replace(" ","-").lower()
        driver.find_element(By.XPATH, f"//a[contains(@href, '{web_check}')]").click()
        check_bundle = True

if check_bundle == False:
    print('No bundles to check out today')
    driver.quit()