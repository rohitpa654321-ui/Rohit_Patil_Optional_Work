# WAP to replace all occurence pf  "Jawa" to "Python" in the above file

with open("practice.txt","r") as f:
    data = f.read()

new_data = data.replace("Jawa","Python")

print(new_data)

with open("practice.txt","w") as f:
    f.write(new_data)