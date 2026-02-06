class car:
  def __init__(self, brand, model):
    self.brand = brand
    self.model= model

  def move(self):
    print("Drive!")

class boat:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Sail!")

class Plane:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("fly!")

car1 = car("Ford", "Mustang")       #Create a car class
boat1 = boat("Ibiza", "Touring 20") #Create a boat class
plane1 = Plane("Boeing", "747")     #Create a plane class

for x in (car1, boat1, plane1):
  x.move()