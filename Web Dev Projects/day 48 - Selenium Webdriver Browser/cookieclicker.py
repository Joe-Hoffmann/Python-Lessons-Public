import time
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://orteil.dashnet.org/experiments/cookie/")

cookie_click = driver.find_element(By.ID, value="cookie")
store_names = driver.find_elements(By.CSS_SELECTOR, value="#store div")
stores = []
for name in range(len(store_names)-1):
    store = store_names[name].get_attribute("id")
    stores.insert(0, store)

click_away = datetime.now() + timedelta(minutes=5)

while datetime.now() <= click_away:
    end_time = datetime.now() + timedelta(seconds=5)
    while datetime.now() <= end_time:
        cookie_click.click()
    buy_upgrades = True
    while buy_upgrades == True:
        my_cookies = driver.find_element(By.ID, value="money")
        my_cookies = int(my_cookies.text)
        try:
            check_store = driver.find_elements(By.CSS_SELECTOR, value="#store b")
        except StaleElementReferenceException:
            time.sleep(.01)
        check_prices = []
        for n in check_store:
            info = n.text
            if info != "":
                price = ''.join(filter(str.isdigit, info))
                check_prices.insert(0, int(price))
        for prices in check_prices:
            if my_cookies > prices:
                list_spot = check_prices.index(prices)
                purchase_from = stores[list_spot]
                try:
                    driver.find_element(By.ID, value=f"{purchase_from}").click()
                except StaleElementReferenceException:
                    time.sleep(.01)
                my_cookies = driver.find_element(By.ID, value="money")
                my_cookies = int(my_cookies.text)
                print(my_cookies)
            if my_cookies < check_prices[-1]:
                buy_upgrades = False
cps = driver.find_element(By.ID, value="cps")
print(cps.text)

