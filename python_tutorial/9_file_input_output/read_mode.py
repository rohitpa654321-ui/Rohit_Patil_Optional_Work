f = open("demo.txt","r")

data = f.read(10)
line1 = f.readline()
line2 = f.readline()

f.close()

print(data)
print(line1)
print(line2)