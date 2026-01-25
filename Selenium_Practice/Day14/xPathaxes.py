from selenium import webdriver
from selenium.webdriver.chrome.service import service, Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://money.rediff.com/index.html")
driver.maximize_window()

# Self

text_msg = driver.find_element(By.XPATH, "//span[contains(text(),'INTECO')]/self::span").text
print(text_msg)

# parent

text_msg1 = driver.find_element(By.XPATH, "//span[contains(text(),'INTECO')]/parent::a").text
print(text_msg1)

text_msg2 = driver.find_element(By.XPATH, "//span[contains(text(),'INTECO')]/ancestor::a/child::span").text
print(text_msg2, len(text_msg2))

text_msg3 = driver.find_element(By.XPATH, "//span[contains(text(),'INTECO')]/ancestor::a/descendant::span").text
print(text_msg3, len(text_msg3))

text_msg4 = driver.find_element(By.XPATH, "//span[contains(text(),'INTECO')]/ancestor::a/following::span").text
print(text_msg4, len(text_msg4))

text_msg5 = driver.find_element(By.XPATH, "//span[contains(text(),'INTECO')]/ancestor::a/parent::*/descendant::a").text
print(text_msg5, len(text_msg5))

text_msg6 = driver.find_element(By.XPATH, "//span[contains(text(),'INTECO')]/ancestor::a/span/following-sibling::span").text
print(text_msg6, len(text_msg6))
