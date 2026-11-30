# using for

# Q 1. print the elements of the following list usinng a loop:
# [1,4,9,16,25,36,49,64,81,100]

list = [1,4,9,16,25,36,49,64,81,100]

for el in list:
    print(el)

print("1..................................\n")

# Q 2. Search for a number x in thes tuple using loop:
# (1,4,9,16,25,36,49,64,81,100)

tuple = (1,4,9,16,25,36,49,64,81,100)

x = int(input("Enter number : "))
i = 0
for el in tuple:
    if el == x:
        print("got the number at index : ",i)
        break
    i += 1