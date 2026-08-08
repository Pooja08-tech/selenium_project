import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice")
name="pooja"
driver.find_element(By.XPATH,"//input[@class='inputs']").send_keys(name)
driver.find_element(By.CSS_SELECTOR,"#alertbtn").click()
#to switch driver to alert
time.sleep(2)
alert=driver.switch_to.alert
Text=alert.text
print(Text)
alert.accept()
assert name in Text
time.sleep(5)