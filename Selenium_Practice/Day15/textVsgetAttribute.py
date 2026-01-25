from selenium import webdriver
from selenium.webdriver.chrome.service import service, Service
from selenium.webdriver.common.by import By

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://demo.nopcommerce.com/register")
driver.maximize_window()

inputbox = driver.find_element(By.XPATH, '//input[@id="small-searchterms"]')
inputbox.send_keys("macbook pro")
print("Text: ", inputbox.get_attribute('value'))
inputbox.clear()
inputbox.send_keys("Apple macbook")
print("Text: ", inputbox.get_attribute('value'))

# text: Returns the inner text of the element

# get_Attribute() - Returns any attribute value of the element
