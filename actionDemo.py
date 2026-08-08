import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

driver.maximize_window()
action=ActionChains(driver)
action.double_click(driver.find_element(By.CSS_SELECTOR,"input[value='radio1']")).click()
action.move_to_element(driver.find_element(By.CSS_SELECTOR,"button[id='mousehover']")).perform()

#action.context_click(driver.find_element(By.LINK_TEXT,"Top")).perform()
time.sleep(2)
action.move_to_element(driver.find_element(By.LINK_TEXT,"Reload")).click()