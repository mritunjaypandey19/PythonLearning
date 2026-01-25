from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# Replace with the actual path to your driver executable
driver_path = "C:/Drivers/chromedriver-win64/chromedriver.exe"
service = Service(executable_path=driver_path)
driver = webdriver.Chrome(service=service)
driver.get("https://www.example.com")
# ... your test code ...
driver.quit()