from selenium import webdriver
from selenium.webdriver.chrome.service import service, Service
from selenium.webdriver.common.by import By

serv_obj = Service()
driver = webdriver.Chrome(service=serv_obj)
driver.implicitly_wait(10)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

# Select specific checkbox
# driver.find_element(By.XPATH,"//input[@id='monday']").click()

# Select all the checkboxes

allCheckboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")

print(len(allCheckboxes))

# Approach 1
for i in range(len(allCheckboxes)):
    allCheckboxes[i].click()

# Approach 2
for checkbox in allCheckboxes:
    weekname = checkbox.get_attribute('id')
    if weekname == 'monday' or weekname == 'sunday':
        if checkbox.is_selected():
            checkbox.click()
