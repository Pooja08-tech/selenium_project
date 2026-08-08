import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice")
time.sleep(5)

checkboxs=driver.find_elements(By.CSS_SELECTOR,"input[type='checkbox']")
print(len(checkboxs))
for checkbox in checkboxs:
    if checkbox.get_attribute("value")=="option2":
        checkbox.click()
        assert checkbox.is_selected()
        break

radios=driver.find_elements(By.XPATH,"//input[@type='radio']")
print(len(radios))

for radio in radios:
    if radio.get_attribute("value")=="radio1":
        radio.click()
        assert radio.is_selected()
        break
