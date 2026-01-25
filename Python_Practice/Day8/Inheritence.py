# Ex: Single Inheritence
from symtable import Class


class A:
    def m1(self):
        print('This is a method from class A')


class B(A):
    def m2(self):
        print('This is a method from class B')


obj1 = B()
obj1.m1()
obj1.m2()


class Add:
    a, b = 10, 20

    def sum(self):
        print(self.a + self.b)


class Sub(Add):
    x, y = 200, 100

    def sub(self):
        print(self.x - self.y)


obj2 = Sub()
obj2.sum()
obj2.sub()


# Ex: Multi level inheritence

class A:
    a, b = 10, 20

    def m1(self):
        print(self.a + self.b)


class B(A):
    x, y = 200, 100

    def m2(self):
        print(self.x - self.y)


class C(B):
    m, n = 20, 10

    def m3(self):
        print(self.m * self.n)


cobj = C()
cobj.m1()
cobj.m2()
cobj.m3()


# Ex: Hierarchy inheritence

class A:
    a, b = 10, 20

    def m1(self):
        print(self.a + self.b)


class B(A):
    x, y = 200, 100

    def m2(self):
        print(self.x - self.y)


class C(A):
    m, n = 20, 10

    def m3(self):
        print(self.m * self.n)


bobj = B()
bobj.m1()
bobj.m2()

cobj = C()
cobj.m1()
cobj.m3()


# Ex: Multiple inheritence

class A:
    a, b = 10, 20

    def m1(self):
        print(self.a + self.b)


class B:
    x, y = 200, 100

    def m2(self):
        print(self.x - self.y)


class C(A, B):
    m, n = 20, 10

    def m3(self):
        print(self.m * self.n)


cobj = C()
cobj.m1()
cobj.m2()
cobj.m3()


# Ex: Calling parent class method using child class - super() - Overiding

class A:
    def m1(self):
        print('This is a method from class A')


class B(A):
    def m1(self):
        print('This is a method from class B')
        super().m1()


bobj = B()
bobj.m1()


# Ex: Overiding methods

class A:
    a, b = 10, 20


class B(A):
    i, j = 200, 100

    def m(self, x, y):
        print(x + y)
        print(self.i + self.j)
        print(self.a + self.b)


bobj = B()
bobj.m(1000, 2000)


# Ex: Overiding variables

class Parent():
    name = 'John'


class Child(Parent):
    name = 'Merry'

    def test(self):
        print(super().name)


objc = Child()
print(objc.name)
objc.test()


#: Overiding methods

class Bank():
    def rateOfInterest(self):
        return 0


class xBank(Bank):
    def rateOfInterestxBank(self):
        return 10


class yBank(Bank):
    def rateOfInterestyBank(self):
        return 12


objx = xBank()
objy = yBank()
print(objx.rateOfInterestxBank())
print(objy.rateOfInterestyBank())


# Ex: Overloading (Polymorphism)

class Human:
    def sayHello(self, name=None):
        if name is not None:
            print('Hello ' + name)
        else:
            print('Hello')


h = Human()
h.sayHello('John')
h.sayHello()


# Ex: Overloading

class Cal:
    def add(self, a=0, b=0, c=0):
        print(a + b + c)


calobj = Cal()
calobj.add()
calobj.add(10)
calobj.add(10, 20)
calobj.add(100, 200, 300)
