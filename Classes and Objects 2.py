class Dogs: 
    def __init__ (self, breed, age, weight, colour):
        self.breed = breed 
        self.age = age
        self.weight = weight
        self.colour = colour
        self.name = ""
        self.trained = False

    def birthday (self):
        self.age = self.age + 1

    def dogname (self, n):
        self.name = n

    def traindog (self):
        self.trained = True
        print (self.name, " is now trained")

    

dog1 = Dogs ("chihuahua", 3, 8,"brown")
print (dog1.breed)
print (dog1.colour)
print (dog1.age)
dog1.birthday ()
print (dog1.age)
print (dog1. weight)
dog1.dogname ("oreo")
print (dog1.name)
print (dog1.trained)
dog1.traindog ()

dog2 = Dogs ("doberman", 5, 25, "black")
print (dog2.breed)
print (dog2.colour)
print (dog2.age)
dog2.birthday ()
dog2.birthday ()
print (dog2.age)
print (dog2.weight)
print (dog2.name)
print (dog2.trained)
dog2.traindog ()
