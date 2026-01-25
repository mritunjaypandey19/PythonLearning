class Car:

  def move(self):
    print("Drive!")

class Boat:

  def move(self):
    print("Sail!")

class Plane:

  def move(self):
    print("Fly!")

car1 = Car()       #Create a Car object
boat1 = Boat() #Create a Boat object
plane1 = Plane()     #Create a Plane object

for x in (car1, boat1, plane1):
  x.move()
