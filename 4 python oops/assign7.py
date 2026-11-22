class Person:

    # Constructor with default parameters
    def __init__(self, name, age=None, address=None):
        self.name = name
        self.age = age
        self.address = address

    def display(self):
        print("Name:", self.name)

        if self.age is not None:
            print("Age:", self.age)

        if self.address is not None:
            print("Address:", self.address)


# Object with name only
p1 = Person("Utkarsh")

# Object with name and age
p2 = Person("Rahul", 20)

# Object with name, age, and address
p3 = Person("Aman", 21, "Delhi")


print("Person 1 Details:")
p1.display()

print("\nPerson 2 Details:")
p2.display()

print("\nPerson 3 Details:")
p3.display()