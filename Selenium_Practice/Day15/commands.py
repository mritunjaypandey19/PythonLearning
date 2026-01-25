from selenium import webdriver
from selenium.webdriver.chrome.service import service, Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://demo.nopcommerce.com/register")
driver.maximize_window()

# Application commands
# get()
# title
# current_url
# page_source

print(driver.title)
print(driver.current_url)
# print(driver.page_source)


# Conditional commands
# is_displayed()
# is_enabled()
# is_selected()

firstName = driver.find_element(By.XPATH, "//input[@id='FirstName']")
print('Display status: ', firstName.is_displayed())
print('Display status: ', firstName.is_enabled())

rd_Male = driver.find_element(By.XPATH, "//input[@id='gender-male']")
rd_female = driver.find_element(By.XPATH, "//input[@id='gender-female']")

print('Male unselected: ', rd_Male.is_selected())
print('Female unselected: ', rd_female.is_selected())
rd_female.click()
print('Female selected: ', rd_female.is_selected())
print('Male unselected: ', rd_Male.is_selected())

rd_Male.click()
print('Female unselected: ', rd_female.is_selected())
print('Male selected: ', rd_Male.is_selected())

driver.quit()
