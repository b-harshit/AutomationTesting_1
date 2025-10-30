import os
import time
# pip install selenium
from selenium import webdriver

os.environ['PATH']+= r"C:/SeleniumDrivers"
# we need to download chrome driver .exe file to our computer
driver=webdriver.Chrome()

# Keep browser open for 10 seconds
# time.sleep(10)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
my_element=driver.find_element("id","opentab")
my_element.click()

time.sleep(10)