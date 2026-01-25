from selenium import webdriver
from selenium.webdriver.chrome.service import service, Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://demo.nopcommerce.com/login")
driver.maximize_window()

# Absolute xPath
time.sleep(5000)
driver.find_element(By.XPATH,'//input[@name="Email"]').send_keys("jay.mritunjayp@gmail.com")
driver.find_element(By.XPATH,'//input[@name="Password"]').send_keys("Test@12345")
driver.find_element(By.XPATH,'//button[contains(text(), "Log in")]').click()
button_text = driver.find_element(By.XPATH,'//button[contains(text(), "Log in")]').text.strip()

print(f"Button text is: {button_text}")

driver.close()

