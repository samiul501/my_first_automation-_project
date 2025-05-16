import driver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
test_options = webdriver.ChromeOptions()
'''chrome_options.add_experimental_option("useAutomationExtension", False)'''
test_options.add_experimental_option("excludeSwitches",["enable-automation"])

driver = webdriver.Chrome(options=test_options)
driver.maximize_window()
driver.get("https://katalon-demo-cura.herokuapp.com/profile.php#login")#2. goto the http://www.google.com
time.sleep(5)
username = driver.find_element(By.CSS_SELECTOR,"input#txt-username")
username.send_keys("John Doe")
time.sleep(5)
password = driver.find_element(By.CSS_SELECTOR,"input#txt-password")
password.send_keys("ThisIsNotAPassword")
time.sleep(5)
button = driver.find_element(By.CSS_SELECTOR,"button#btn-login")
button.click()
time.sleep(5)