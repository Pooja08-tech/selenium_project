import openpyxl

book = openpyxl.load_workbook('C:\\Users\\admin\\OneDrive\\Desktop\\PythonDemo.xlsx')
sheet= book.active
cell= sheet.cell(row= 1,column=2)
print(cell.value)

#to add value in excel
sheet.cell(row= 2,column=2).value ="Rahul"
print(sheet.cell(row= 2,column=2).value)

print(sheet.max_row)
print(sheet.max_column)

print(sheet['C4'].value)

for i in range(1,sheet.max_row+1):
    if sheet.cell(row=i,column=1).value=="testcase2":
        for j in range(1,sheet.max_column+1):
            print(sheet.cell(row=i,column=j).value)