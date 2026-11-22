# Herbivore Class
class Herbivore:
    def __init__(self):
        self.herb_food = "Plants"

    def eat_plants(self):
        print("Herbivore eats plants")


# Carnivore Class
class Carnivore:
    def __init__(self):
        self.meat_food = "Meat"

    def eat_meat(self):
        print("Carnivore eats meat")


# Animal Class
class Animal:
    def __init__(self, name):
        self.name = name

    def sleep(self):
        print(f"{self.name} is sleeping")


# Bear Class using Multiple Inheritance
class Bear(Herbivore, Carnivore, Animal):

    def __init__(self, name):
        Animal.__init__(self, name)
        Herbivore.__init__(self)
        Carnivore.__init__(self)

    def display(self):
        print("Animal Name:", self.name)
        print("Herbivore Food:", self.herb_food)
        print("Carnivore Food:", self.meat_food)


# Example Usage
b = Bear("Brown Bear")

b.display()
b.eat_plants()
b.eat_meat()
b.sleep()