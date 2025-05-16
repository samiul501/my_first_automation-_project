from selenium import webdriver

import time

driver = webdriver.Chrome() # 1. Open the Google Chrome

driver.get("https://katalon-demo-cura.herokuapp.com/profile.php#login")

username = driver.find_element("name","username")
username.send_keys("John Doe")

password = driver.find_element("name","password")
password.send_keys("ThisIsNotAPassword")

button = driver.find_element("id","btn-login")
button.click()

text_check_point = driver.find_element("xpath","/html/body/section/div/div/div/h2")
text = text_check_point.text

#print(text)

assert "Make Appointment" in text


time.sleep(10)

driver.quit()
