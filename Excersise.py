import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

value=input("Enter food name:")
driver=webdriver.Chrome()
driver.implicitly_wait(2)
driver.get("https://rahulshettyacademy.com/seleniumPractise")

driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys(value)
time.sleep(2)
results=driver.find_elements(By.XPATH,"//div[@class='products']/div")
count=len(results)
print(count)
assert count > 0
for result in results:
    result.find_element(By.XPATH,"div/button").click()

#exc2


VeggieName= driver.find_elements(By.XPATH, "//h4[@class='product-name']")

actual_list=[i.text for i in VeggieName]

unexpectedness = ["Cucumber - 1 Kg", "Raspberry - 1/4 Kg", "Strawberry - 1/4 Kg"]

assert actual_list == unexpectedness




driver.find_element(By.CSS_SELECTOR,"img[alt='Cart']").click()

driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()

prices=driver.find_elements(By.XPATH,"//tr/td[5]/p")
sum=0
for price in prices:
    sum= sum+int(price.text)
print(sum)

totalAmt=int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)

assert sum==totalAmt




driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")

driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
wait=WebDriverWait(driver,10)#EXPLICITWAIT
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))


#EXCERSICE
FinalAmount=float(driver.find_element(By.CSS_SELECTOR,".discountAmt").text)

assert totalAmt > FinalAmount




driver.find_element(By.XPATH,"//button[text()='Place Order']").click()
