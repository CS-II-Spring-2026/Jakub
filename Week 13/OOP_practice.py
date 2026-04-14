class Car:
    def __init__(self, model, make, speed):
        self.make = make
        self.model = model
        self.speed = speed

# method to drive the car
    def drive(self):
        print(self.make, self.model, "is driving at", self.speed, "mph.")

    def accelerate(self, amount):
        self.speed += amount
        print(self.make, self.model, "sped up to", self.speed, "mph.")


# objects
car1 = Car("Toyota", "Camry", 60)
car2 = Car("Honda", "Civic", 55)

<!-- # printing the car details
print(car1.make)
print(car1.model)
print(car1.speed) -->

# methods
car1.drive()
car1.accelerate(10)
