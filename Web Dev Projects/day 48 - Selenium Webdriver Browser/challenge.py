from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("http://secure-retreat-92358.herokuapp.com/")
# driver.get("https://en.wikipedia.org/wiki/Main_Page")

# article_count = driver.find_elements(By.CSS_SELECTOR, value="#articlecount a")
# print(article_count[1].text)

#article_count[1].click()

# all_portals = driver.find_element(By.LINK_TEXT, value="Content portals")
# all_portals.click()

# search = driver.find_element(By.NAME, value="search")
# search.send_keys("Python", Keys.ENTER)

fn_input = driver.find_element(By.NAME, value="fName")
fn_input.send_keys("Joe")
ln_input = driver.find_element(By.NAME, value="lName")
ln_input.send_keys("Hoff")
email_input = driver.find_element(By.NAME, value="email")
email_input.send_keys("hoff@email.com")
submit_key = driver.find_element(By.CLASS_NAME, value="form-signin button")
submit_key.click()