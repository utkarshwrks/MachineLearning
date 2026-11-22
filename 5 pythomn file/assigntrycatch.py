try:
    f = open("dataa.txt", 'r')
    print(f.read())

except FileNotFoundError:
    print("File not found")