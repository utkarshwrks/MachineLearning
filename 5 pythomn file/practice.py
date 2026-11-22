data=True

with open("sample.txt",'r') as f:
    while(data):
        data=f.readline()

        if("bhen" in data):
            print("word found")
            break
        