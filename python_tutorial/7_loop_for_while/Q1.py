# simple code base :
count = 1
while count <= 5:
    print(count)
    count += 1
print("--------------------------------\n")

# Q 1. print number 1 to 100
i = 1
while i <=100:
    print(i)
    i += 1
print("--------------------------------\n")

# Q 2. print 100 to 1:
i = 100
while i >= 1:
    print(i)
    i -= 1
print("--------------------------------\n")


# Q 3. print the multiplication table of a number n:

n = int (input("Enter number : "))
i = 1
while i <= 10 :
    print(i*n)
    i += 1
print("--------------------------------\n")

# Q 4. print the elementss of the following list using loop:
# [1,4,9,16,25,36,49,64,81,100]

list = [1,4,9,16,25,36,49,64,81,100]
i = 0 
while i < len(list):
    print(list[i])
    i += 1
print("--------------------------------\n")

# Q 5.1 Search for a number x in this tuple using loop:
# [1,4,9,16,25,36,49,64,81,100]


tuple = [1,4,9,16,25,36,49,64,81,100]
x = int(input("Enter number to search : "))
i = 0
while i <= tuple[-1]:

    if i in tuple :
        if i == x :
            print("got the nummber at index : ",tuple.index(i))
            break      
    i += 1
i=0
while i <= tuple[-1]:

    if i not in tuple :
        if i == x :
            print("not found the number")
            break      
    i += 1

    
print("--------------------------------\n")

# Q 5.2 Search for a number x in this tuple using loop:
# [1,4,9,16,25,36,49,64,81,100]

num = [1,4,9,16,25,36,49,64,81,100]
x = int(input("Enter number to search : "))
i = 0

while i < len(num):
    if (num[i] == x):
        print(f"Got the number at index : {i}")    
        break
    i += 1
else:
    print("not found the number")

print("--------------------------------\n")