# CSS selector:

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://www.facebook.com")
driver.maximize_window()

# tag & id
# Syntax: tagname#valueofID - Ex: input#email  (tag is optional)

driver.find_element(By.CSS_SELECTOR, "input#email").send_keys("abc")
driver.find_element(By.CSS_SELECTOR, "#email").send_keys("abc")
driver.find_element(By.ID, "email").clear()

# tag & class
# Syntax: tagname.valueofClass - Ex: input.inputtext _55r1 _6luy  (tag is optional)

driver.find_element(By.CSS_SELECTOR, "input.inputtext").send_keys("abc@gmail.com")
driver.find_element(By.CSS_SELECTOR, ".inputtext").send_keys("abc123@gmail.com")
driver.find_element(By.ID, "email").clear()

# attribute
# Syntax: tagname[attribute=value] - Ex: input[Class=inputtext _55r1 _6luy]  (tag is optional)

driver.find_element(By.CSS_SELECTOR, "input[data-testid=royal-email]").send_keys("abc@gmail.com")
driver.find_element(By.CSS_SELECTOR, "[data-testid=royal-email]").send_keys("abc123@gmail.com")
driver.find_element(By.ID, "email").clear()

# tag , class & attribute

# Syntax: tagname.valueofClass[attribute=value] - Ex: input.inuttext[Class=inputtext _55r1 _6luy]  (tag is optional)

driver.find_element(By.CSS_SELECTOR, "input.inputtext[data-testid=royal-pass]").send_keys("xyz")
