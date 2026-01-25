from selenium import webdriver
from selenium.webdriver.chrome.service import service, Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

sliders = driver.find_elements(By.CLASS_NAME, "slider-img")
print(len(sliders))

links = driver.find_elements(By.TAG_NAME, "a")
print(len(links))
