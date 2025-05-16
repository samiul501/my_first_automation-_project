from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()#1. Open the Google Chrome

driver.get("https://www.saucedemo.com/")#2. goto the http://www.google.com

# search_box = driver.find_element("name", "q")

# search_box.send_keys("What is Python")#3. type "Python" in the serach input field

# search_box.send_keys(Keys.RETURN)#4Enter. Press

time.sleep(100)
driver.quit()