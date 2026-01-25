from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://demo.nopcommerce.com/register")
driver.maximize_window()
driver.get("https://google.com")
driver.save_screenshot("screenshot.png")

driver.back()
driver.forward()
driver.refresh()

driver.close()
driver.quit()
