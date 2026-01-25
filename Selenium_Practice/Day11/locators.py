from selenium import webdriver
from selenium.webdriver.chrome.service import service, Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

# id & name locators

driver.find_element(By.ID, "small-searchterms").send_keys("Laptop")
driver.find_element(By.NAME, "q").send_keys("Lenovo")

# Link text and Partial link text

# driver.find_element(By.LINK_TEXT,"Register").click()
driver.find_element(By.PARTIAL_LINK_TEXT, "Reg").click()

driver.close()
driver.quit()
