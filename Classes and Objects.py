class Furniture:
    # Instance variables 
    # Defined with something called a constructor
    # Helps initialise properties of object
    def __init__ (self,material,colour):
        self.material = material
        self.colour = colour
        self.age = 0

    def agefurniture (self, n):
        self.age = self.age + n

# Creating objects 

chair = Furniture ("wood","brown")
print (chair.material)
print (chair.colour)
print (chair.age)
chair.agefurniture (5)
print (chair.age)

table = Furniture ("metal","silver")
print (table.material)
print (table.colour)

# Imagine its the real world - object oriented programming - all have properties
# and they have functionalities - put into category e.g. notebook in stationary
# so this is all done by classes and objects - class can put these properties
# and functionalities together - a blueprint - describes n number of different
# instances are the objects of the class 
