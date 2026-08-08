class Cal:
    num=10

    def __init__(self,a,b):
        self.a=a
        self.b=b
    print("This is one and only class constructor")

    def getData(self):
        print("Hello it is class method")

    def sum(self):
        return self.a + self.b + Cal.num

obj=Cal(10, 20)
obj.getData()
print(obj.sum())