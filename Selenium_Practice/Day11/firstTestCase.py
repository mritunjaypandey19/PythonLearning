from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)
wait = WebDriverWait(driver, 10)
driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()
username_input = wait.until(EC.presence_of_element_located((By.NAME, "username")))
username_input.send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")
driver.find_element(By.XPATH, '//button[@type="submit"]').click()
time.sleep(5)
driver.save_screenshot(f"snap_{int(time.time())}.png")

act_title = driver.title
exp_title = "OrangeHRM"

if act_title == exp_title:
    print("Login test passed")
else:
    print("Login test failed")
