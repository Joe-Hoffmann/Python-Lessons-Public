import time
from PIL import ImageGrab, ImageOps
import numpy as np
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys


avail_modes = ['day','night']
game_mode = input("Enter which mode you would like to play? (Day or Night): ").lower()
while game_mode not in avail_modes:
    game_mode = input("Please enter one of the following modes. (Day or Night): ").lower()

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
actions = ActionChains(driver)

if game_mode == 'day':
    driver.get("https://trex-runner.com/")
    reset_box = (530, 475, 745, 545)
    dino_box = (300, 550, 400, 560)
    close_box = (420, 550, 460, 560)
    far_box = (465, 550, 615, 560)
    np_location = 0
    color_to_check = 83
else:
    driver.get(f"https://trex-runner.com/{game_mode}/")
    reset_box = (535, 400, 750, 485)
    dino_box = (350, 470, 410, 490)
    close_box = (410, 470, 460, 490)
    far_box = (465, 470, 605, 490)
    np_location = -1
    color_to_check = 251
    

time.sleep(3)
game = driver.find_element('tag name', "body")

gameOn = True
game.send_keys(Keys.UP)
start_time = time.perf_counter()
actions.key_down(Keys.DOWN).perform()
while gameOn == True:
    run_time = time.perf_counter()
    duration = run_time - start_time
    reset_image = ImageGrab.grab(reset_box)
    reset_gray = ImageOps.grayscale(reset_image)
    end_or_no = np.array(reset_gray.getcolors())
    if end_or_no[np_location][1] == color_to_check and end_or_no[np_location][0] > 1000:
        gameOn = False
    else:
        dino_image = ImageGrab.grab(dino_box) # Taking screenshot of location indicated by dino_box values
        dino_gray = ImageOps.grayscale(dino_image) # Changing picture from RGB scale to grayscale
        dino_array = np.array(dino_gray.getcolors()) # Getting array of grayscale pixels - [number of pixels, color code (ex. 83 == black)]
        if dino_array[np_location][1] == color_to_check and dino_array[np_location][0] > 0: # Checking for any black (83) or white (251) pixels to see if the dino is on the ground
            close_image = ImageGrab.grab(close_box) 
            close_gray = ImageOps.grayscale(close_image) 
            close_array = np.array(close_gray.getcolors())
            if close_array[np_location][1] == color_to_check: # Checking array for the color (black or white depending on game mode) indicating obsticals coming
                actions.key_up(Keys.DOWN).perform()
                game.send_keys(Keys.UP)
                far_box = (far_box[0] + 4, far_box[1], far_box[2] + 4, far_box[3]) # Lengthening the screenshot box as the game gets faster
                far_image = ImageGrab.grab(far_box)
                far_gray = ImageOps.grayscale(far_image)
                far_array = np.array(far_gray.getcolors())
                time.sleep(.2 - (duration*.002))
                if far_array[np_location][1] != color_to_check:
                    time.sleep(.3)
                actions.key_down(Keys.DOWN).perform()
                close_box = (close_box[0] + 4, close_box[1], close_box[2] + 4, close_box[3]) # Lengthening the screenshot box as the game gets faster
