# from selenium import webdriver
# from selenium.webdriver.chrome.service import service, Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.action_chains import ActionChains


# serv_obj = Service()
# driver = webdriver.Chrome(service=serv_obj)

# driver.get("https://python.org/")
# driver.maximize_window()

# # Locate the Downloads menu element
# downloads_menu = driver.find_element(By.XPATH, "//li[@id='downloads']/a")

# # Perform mouse hover using ActionChains
# actions = ActionChains(driver)
# actions.move_to_element(downloads_menu).perform()

# windowsMenu = driver.find_element(By.XPATH,"//ul[@role='menu']//a[normalize-space()='Windows']")
# print(windowsMenu.text)
# macMenu = driver.find_element(By.XPATH,"//ul[@role='menu']//a[normalize-space()='macOS']")
# print(macMenu.text)
# androidMenu = driver.find_element(By.XPATH,"//ul[@role='menu']//a[normalize-space()='Android']")
# print(androidMenu.text)

# windowsMenu.click()
# headerText = driver.find_element(By.XPATH,"//h1[@class='page-title']").text
# if headerText == "Python Releases for Windows":
#     print("Windows menu is working fine")
# driver.back()
# actions.move_to_element(downloads_menu).perform()
# macMenu.click()
# headerText = driver.find_element(By.XPATH,"//h1[@class='page-title']").text
# if headerText == "Python Releases for macOS":
#     print("macOS menu is working fine")
#     downloads_links = driver.find_elements(By.XPATH,'Windows installer')
#     print(f"Available Downloads for Windows: {downloads_links}")
#     for link in downloads_links:
#         print(link.text)
#         link.click()
#     #driver.find_element(By.LINK_TEXT,"//a[contains(text(),'Latest Python install manager - Python install man')]").click()
# driver.back()
# actions.move_to_element(downloads_menu).perform()
# androidMenu.click()
# headerText = driver.find_element(By.XPATH,"//h1[@class='page-title']").text
# if headerText == "Python Releases for Android":
#     print("Android menu is working fine")


# # Clean up
# driver.quit()

