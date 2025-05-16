from selenium import webdriver

from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome() # 1. Open the Google Chrome

def test():
    driver.get("https://www.google.com") # 2. goto the http://www.google.com
    search_box = driver.find_element("name","q")
    search_box.send_keys("What is Python") # 3. type "Python" in the search input field
    search_box.send_keys(Keys.RETURN) # 4. Press Enter
    time.sleep(2)
    driver.quit()

test()