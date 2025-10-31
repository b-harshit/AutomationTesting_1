import os
import time
# pip install selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

os.environ['PATH']+= r"C:/SeleniumDrivers"
# we need to download chrome driver .exe file to our computer
driver=webdriver.Chrome()

# Keep browser open for 10 seconds
# time.sleep(10)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
# to wait for the site to load
# driver.implicitly_wait(3)

my_element=driver.find_element("id","opentab")
my_element.click()

# element_name = driver.find_element("class name", "btn-style")

# print(f"{element_name.text=='Completed!'}")

WebDriverWait(driver,15).until(
  EC.text_to_be_present_in_element(
      (By.CLASS_NAME, 'btn-style'),# Element filtration
       'Completed!' # The expected text

  )
)
