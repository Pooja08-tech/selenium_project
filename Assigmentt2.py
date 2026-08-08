import time

from selenium import webdriver
from selenium.webdriver.common.by import By



driver=webdriver.Chrome()
driver.implicitly_wait(5)


driver.get("https://rahulshettyacademy.com/loginpagePractise/")


driver.find_element(By.XPATH,"//div/a[1]").click()

windowsOpened =  driver.window_handles

driver.switch_to.window(windowsOpened[1])
sentences = driver.find_element(By.XPATH, "//div/p[2]").text
var=sentences.split("at")[1].strip().split(" ")[0]
print(var)

driver.switch_to.window(windowsOpened[0])
driver.find_element(By.CSS_SELECTOR,"#username").send_keys(var)
driver.find_element(By.CSS_SELECTOR,"#password").send_keys(var)
driver.find_element(By.NAME,"terms").click()
driver.find_element(By.CSS_SELECTOR,"#signInBtn").click()
time.sleep(2)
alert=driver.find_element(By.CSS_SELECTOR,".alert-danger").text
print(alert)