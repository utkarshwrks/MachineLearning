class Player:

    # Class Variable
    player_count = 0

    def __init__(self, name, level):
        self.name = name
        self.level = level

        # Increase player count whenever object is created
        Player.player_count += 1

    def display(self):
        print(f"Player Name: {self.name}")
        print(f"Player Level: {self.level}")


# Creating Objects
p1 = Player("Alex", 5)
p2 = Player("John", 10)
p3 = Player("Max", 7)

# Display Player Details
p1.display()
print()

p2.display()
print()

p3.display()
print()

# Display Total Players Created
print("Total Players Created:", Player.player_count)