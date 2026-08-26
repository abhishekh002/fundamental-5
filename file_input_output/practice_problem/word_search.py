data = True
line = 1
word = "python"
with open("partice.txt", "r") as f:
    while data:
        data = f.readline()
        if (word in data):
            print(f"{word} is found in line {line}")
            break
        print(data)
        line +=1 