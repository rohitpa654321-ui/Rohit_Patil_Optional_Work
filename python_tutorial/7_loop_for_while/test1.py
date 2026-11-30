# Q 1. print traingle with dots

base = int(input("enteer the number of base :"))

for i in range(0,base + 1):
    a ="."
    print(a*i)

# Q 1.1 print trangle with dots using double for:
print("\n2......................\n")

base = int(input("Enter number : "))
for i in range(0, base + 1):
    print((".")*i)

# spaces
print("\n3..................\n\n")
base = 1
n = int(input("Enter number : "))
r = n
for i in range(base, n + 1):
    print((".")*r)
    r -= 1