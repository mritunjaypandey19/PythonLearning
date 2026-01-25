class Car:
    def __init__(self):
        self.acc=False
        self.brk=False
        self.clutch=False
    
    def start(self):
        self.acc=True
        self.brk=False
        self.clutch=True
        print("Car started")

c1=Car()
c1.start()