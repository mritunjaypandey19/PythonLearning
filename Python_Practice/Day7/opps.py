# Ex: Class

class myClass():
    def myFunc(self):
        pass

    def display(self):
        print("Jay")

    def display1(self, msg):
        print(msg)


obj1 = myClass()
obj1.myFunc()
obj1.display()
obj1.display1("Hello")


class myClass1():
    def m1(self):
        print('This is a instance method.......')

    @staticmethod
    def m2(self, num):
        print('This is a static method')
        print(self, num)


mc = myClass1()
mc.m1()
mc.m2(100, 200)

myClass1.m2(10, 20)


# Ex: Constructor

class myClassC():
    def __init__(self):
        print("This is constructor")

    def m1(self):
        print('hello')

    def m2(self, x, y):
        return (x + y)


mc1 = myClassC()  # Constructor invokes the method automatically
mc1.m1()  # Method have a call explicitly by using object
res = mc1.m2(10, 20)
print(res)
print(mc1.m2(10, 20))


# Ex:
# Req - Emp
# Constructor : eid , ename , sal
# display : print eid,ename,sal

class myClassEmp():
    def __init__(self, eid, ename, sal):
        self.eid = eid
        self.ename = ename
        self.sal = sal

    def display(self):
        print(self.eid, self.ename, self.sal)


e1 = myClassEmp(1011, 'john', 50000)
e1.display()

e2 = myClassEmp(1012, 'marryy', 70000)
e2.display()


# Ex:
# Req - Emp
# Constructor : eid , ename , sal
# Constructor : print eid,ename,sal

class Emp():
    def __init__(self, eid, ename, sal):
        self.eid = eid
        self.ename = ename
        self.sal = sal

    def __str__(self):
        return (self.ename)


e1 = Emp(1011, 'john', 50000)
print(e1)
