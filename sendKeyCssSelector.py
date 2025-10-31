import os
import time
from selenium import webdriver

# To send keys like Shift,CTRL,etc
# from selenium.webdriver.common.keys import Keys


os.environ['PATH']+=r"C:/SeleniumDrivers"
driver=webdriver.Chrome()

driver.get('https://rahulshettyacademy.com/AutomationPractice/')

driver.implicitly_wait(2)
text=driver.find_element("id","displayed-text")

text.send_keys("Testing123")

# BtnClick=driver.find_element("id","confirmbtn")
# BtnClick.click()

# CSS Selector
# btn=driver.find_element("css selector", "input[onclick='return displayConfirm()']")
# btn.click()

btn = driver.find_element("css selector", "input.btn-style[onclick='displayConfirm()']")
btn.click()
# Switch to the alert
alert = driver.switch_to.alert

# Print the alert text
print("Alert text:", alert.text)

# Accept the alert (click OK)
alert.accept()

# to click Cancel
# alert.dismiss()



time.sleep(30)
