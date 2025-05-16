from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()#1. Open the Google Chrome
driver.maximize_window()

driver.get("https://www.saucedemo.com/")#2. goto the http://www.saucedemo.com

element_of_username = driver.find_element("xpath", "/html/body/div[1]/div/div[2]/div[1]/div/div/form/div[1]/input")

element_of_username.send_keys("standard_user")#3. type "Python" in the serach input field
time.sleep(4)
element_of_password = driver.find_element("xpath", "/html/body/div[1]/div/div[2]/div[1]/div/div/form/div[2]/input")

element_of_password.send_keys("secret_sauce")#3. type "Python" in the serach input field
element_of_button = driver.find_element("xpath","/html/body/div/div/div[2]/div[1]/div/div/form/input")
element_of_button.click() # click on the submit button
time.sleep(5)

element_of_atc_button= driver.find_element("xpath","/html/body/div/div/div/div[2]/div/div/div/div[3]/div[2]/div[2]/button")
element_of_atc_button.click()
time.sleep(3)
element_of_cart_button= driver.find_element("xpath","/html/body/div/div/div/div[1]/div[1]/div[3]/a")
element_of_cart_button.click()
time.sleep(3)
element_of_checkout_button= driver.find_element("xpath","/html/body/div/div/div/div[2]/div/div[2]/button[2]")
element_of_checkout_button.click()
time.sleep(3)



element_of_logout= driver.find_element("xpath","/html/body/div/div/div/div[1]/div[1]/div[1]/div/div[2]/div[1]/nav/a[3]")
element_of_logout.click() # click on the submit button

# search_box.send_keys(Keys.RETURN)#4Enter. Press

time.sleep(2)
driver.quit()