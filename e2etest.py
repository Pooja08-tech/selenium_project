import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")

driver.implicitly_wait(5)
driver.find_element(By.CSS_SELECTOR,"a[href*='shop']").click()
products=driver.find_elements(By.XPATH,"//div[@class='card h-100']")#created list for all phones

#this is chaining mathed that we are creating
for product in products:

    productName=product.find_element(By.XPATH,"div/h4").text

    if productName=="Blackberry":
        product.find_element(By.XPATH,"div/button").click()


driver.find_element(By.CSS_SELECTOR,".nav-link.btn.btn-primary").click()
driver.find_element(By.CSS_SELECTOR,".btn.btn-success").click()
driver.find_element(By.CSS_SELECTOR,"input[type='text']").send_keys("ind")
wait=WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located(( By.LINK_TEXT,"India")))
driver.find_element(By.LINK_TEXT,"India").click()
#for checkbox
time.sleep(5)
driver.find_element(By.XPATH,"//div[@class='checkbox checkbox-primary']").click()
driver.find_element(By.CSS_SELECTOR,"input[type='submit'").click()
alert=driver.find_element(By.CLASS_NAME,"alert-success").text

assert "Success! Thank you" in alert

print(alert)
