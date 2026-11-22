# Base Class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")


# Subclass Car
class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats

    def display(self):
        super().display()
        print(f"Seats: {self.seats}")


# Subclass Bike
class Bike(Vehicle):
    def __init__(self, brand, model, engine_cc):
        super().__init__(brand, model)
        self.engine_cc = engine_cc

    def display(self):
        super().display()
        print(f"Engine CC: {self.engine_cc}")


# Example Usage
car1 = Car("Toyota", "Fortuner", 7)
bike1 = Bike("Royal Enfield", "Classic 350", 350)

print("Car Details:")
car1.display()

print("\nBike Details:")
bike1.display()