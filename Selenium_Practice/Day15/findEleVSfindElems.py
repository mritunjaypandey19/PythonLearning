from selenium import webdriver
from selenium.webdriver.chrome.service import service, Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://demo.nopcommerce.com/register")
driver.maximize_window()

# find_element() - Returns single webelement

# 1. Locator matching with the single web element

element = driver.find_element(By.XPATH, '//input[@id="small-searchterms"]')
element.send_keys("macbook pro")

# 2. Locator matching with the multiple web element
time.sleep(2000)
element2 = driver.find_element(By.XPATH, '//div[@class="footer"]//a')
print(element2.text)

# 3 Element not available then throws NoSuchELementException

# loginElement=driver.find_element(By.LINK_TEXT,"log")
# loginElement.click()

# find_elements() - Returns multiple webelements , always returns as list elements

# 1. Locator matching with the single web element

elements = driver.find_elements(By.XPATH, '//input[@id="small-searchterms"]')
print(len(elements))
print(elements[0].text)
elements[0].send_keys("Apple macbook pro")

# 2. Locator matching with the multiple web elements

elements1 = driver.find_elements(By.XPATH, '//div[@class="footer"]//a')
print(len(elements1))
print(elements1[0].text)
for elem in elements1:
    print(elem.text)

# 3 Element not available

loginElement = driver.find_elements(By.LINK_TEXT, "log")
print("Element returned: ", len(loginElement))
