with open("names.txt", 'w') as f:
    for i in range(5):
        data = input("Enter name: ")
        f.write(data + "\n")

with open("names.txt", 'r') as f:
    data = f.read()
    print(data)


import json

# Dictionary of cities and populations
cities = {
    "Delhi": 20000000,
    "Mumbai": 18000000,
    "Bhopal": 2500000
}

# Save dictionary to JSON file
with open("cities.json", "w") as f:
    json.dump(cities, f)

# Load JSON file
with open("cities.json", "r") as f:
    data = json.load(f)

# Print cities and populations
print("City Data:")
for city, population in data.items():
    print(city, ":", population)

# Take new city input
new_city = input("Enter new city name: ")
new_population = int(input("Enter population: "))

# Update dictionary
data[new_city] = new_population

# Save updated data back to JSON file
with open("cities.json", "w") as f:
    json.dump(data, f)

print("New city added successfully!")