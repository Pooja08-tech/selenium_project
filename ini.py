from classdemo import Cal


class Childin(Cal):
    num2=100

    def __init__(self):
        Cal.__init__(self, 2, 10)

    def getalldata(self):
        print("i am execution this as a method")

    def addi(self):
        return self.num2+ self.num+ self.sum()

obj=Childin()
obj.getalldata()
print(obj.addi())