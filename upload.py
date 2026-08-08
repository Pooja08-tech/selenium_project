import time

import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

#creating function for find xlsx row colum
def update_excel_data(file_Path, searchTerm, colName, new_value):
    book=openpyxl.load_workbook(file_path)
    sheet=book.active
    Dict={}

    #for column
    for i in range(1,sheet.max_column+1):

        if sheet.cell(row=1,column=i).value==colName:
             Dict["col"]=i

    #for row
    for i in range(1,sheet.max_row+1):
        for j in range(1,sheet.max_column+1):
            if sheet.cell(row=i,column=j).value==searchTerm:
                Dict["row"]=i

    print(Dict)
    sheet.cell(row=Dict["row"],column=Dict["col"]).value= new_value
    book.save(file_path)

file_path="C:/Users/admin/Downloads/download.xlsx"
fruit_name="Apple"
newValue="900"
driver=webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/upload-download-test/")


driver.find_element(By.ID,"downloadButton").click()

#edit the excel with update value
update_excel_data(file_path,fruit_name,"price",newValue)


#upload

file_input=driver.find_element(By.CSS_SELECTOR,"input[type='file']")
file_input.send_keys(file_path)#we are using this because selenium cant automate window

wait=WebDriverWait(driver,15)
toast_locator=(By.CSS_SELECTOR,".Toastify__toast-body div:nth-child(2)")
wait.until(expected_conditions.visibility_of_element_located(toast_locator))
print(driver.find_element(*toast_locator).text)

priceColumn=driver.find_element(By.XPATH,"//div[text()='Price']").get_attribute("data-column-id")
actual_price=driver.find_element(By.XPATH,"//div[text()='"+fruit_name+"']/parent::div/parent::div/div[@id='cell-"+priceColumn+"-undefined']").text
assert actual_price==newValue