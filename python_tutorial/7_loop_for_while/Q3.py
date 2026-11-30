# Q 1. Print numbers from 1 to 100 using for loop
print("1.....................\n")

for i in range (1,101) :
    print(i)

# Q 2. Print numbers from 100 to 1 using loop
print("\n2. .....................\n")

for i in range (100, 0, -1) :
    print(i)

# Q 3. Print the multiplication table of a number n.
print("\n3.....................\n")
n = int(input("Enter number : "))

for i in range(1,11) :
    print(i*n)