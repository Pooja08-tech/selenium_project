from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(5)
browserveggie=[]
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

#colloect Browserveggi name=list

veggie=driver.find_elements(By.XPATH,"//td[1]")
for ele in veggie:
    browserveggie.append(ele.text)

#copy browselist into or originalveggie

originalveggie=browserveggie.copy()
#sort browserveggi list
browserveggie.sort()
#assert to both list
assert originalveggie==browserveggie