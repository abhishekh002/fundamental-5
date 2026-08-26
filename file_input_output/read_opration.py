with open("sample.txt" , "w") as f:
    f.write("wellcome to new file\nhere we using read and write mode")
    
with open("sample_1" , "a+") as f:
    f.write("\nso this text is add or append to sample file")
    f.seek(0)
    data = f.read()

print(data)
print(type(data))
 # delete file
import os
os.remove("sample.txt")