print("Helloo worlddd")

a=5
b=5
print("The value is",a)
print(a+b)
print(type(a))

#python datatype List
var=[5,8.9,"pooja",4.555,10]
print(var)#[5, 8.9, 'pooja', 4.555, 10]
print(type(var[2]))#'str'
var.insert(2,"Prajapati")#[5, 8.9, 'Prajapati', 'pooja', 4.555, 10]
print(var)#[5, 8.9, 'Prajapati', 'pooja', 4.555, 10]
print(var[-1])#10
print(var[0:4])#[5, 8.9, 'Prajapati', 'pooja']
print(var[1:6:2])#[8.9, 'pooja', 10] Start:end:Steps
var.append("end")
print(var)#[5, 8.9, 'Prajapati', 'pooja', 4.555, 10, 'end']
del var[6]
print(var)#[5, 8.9, 'Prajapati', 'pooja', 4.555, 10]


#python datatype=Tuple(immutable datatype)
tuple=('hehe',8,60)

print(tuple)
#tuple[0]="haha"TypeError: 'tuple' object does not support item assignment
print(tuple)

#Dictionary

#If Else Statement
abnormal="Urvashi"

if abnormal=="Ayushi":
    print("wrong answer")
else:
    print("condition did not match")

print("Urvashi is absolutly abnormal")


#for loop
num=[0,1,3,4,5]
next=0
for i in num:
    next=next+i
print(next)



num = int(input("Enter a num: "))
total = 0

while num != 0:
    total = total + num
    num = int(input("Enter a num: "))

print("Total is:", total)