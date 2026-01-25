from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)
myWait = WebDriverWait(driver, 10)  # Explicit wait declaration
driver.get("https://demo.nopcommerce.com/register")
driver.maximize_window()

searchbox = driver.find_element(By.NAME, 'q')
searchbox.send_keys("Apple")

searchlink = myWait.until(EC.presence_of_element_located((By.XPATH, "//span[text()='Apple MacBook Pro']")))

searchlink.click()
