with open("sample_4.txt", "x+") as f:
    f.write("\nThis text is appended to the sample file, working or not.")
    f.seek(0)
    data = f.read()

print(data)