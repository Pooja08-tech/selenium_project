import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")

#locators in selenium python ID,Xpath,CSSSelector,Classname,name,linkText
driver.find_element(By.NAME,"email").send_keys("Pooja@gmail.com")
driver.find_element(By.NAME,"name").send_keys("POOJA PRAJAPATI")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("POOJA@123")
driver.find_element(By.ID,"exampleFormControlSelect1").send_keys("female")
driver.find_element(By.XPATH,"//input[@value='option1']").click()
driver.find_element(By.XPATH,"//input[@class='btn btn-success']").click()
message=driver.find_element(By.CLASS_NAME,"alert-success").text
driver.find_element(By.CSS_SELECTOR,"input[name='bday']").send_keys("08/12/2025")
print(message)
assert "success"in message
time.sleep(5)