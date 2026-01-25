import time
from selenium import webdriver
from selenium.webdriver.common.by import By


driver=webdriver.Chrome()
driver.maximize_window()

driver.get('https://www.google.com/')

textArea=driver.find_element(By.NAME,'q')

textArea.send_keys('Automation practice')
time.sleep(5)
listOptions=driver.find_elements(By.XPATH,'//ul[@role="listbox"]/li')
#print(listOptions)
print(f'No of list options are : {len(listOptions)}')
time.sleep(5)
for i in listOptions:
    print(f'Suggested texts are : {i.text}')


print('Playback completed')
driver.quit()
