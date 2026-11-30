
# Q 1. Write a program to find the sum of first to n number. (using while)

n = int(input("Enter number : "))
i = 1
sum = 0
while i <= n:
    print(i)
    sum+=i
    i+=1

print(f"\nTotal sum is : {sum}\n")

# Q 2. Write a program to find the factorial of n number. (using for)

print("\n2................................\n")

num = int(input("Enter the number : "))

i = 1
r = 1
while i <= num:
    print(i)
    r*=i
    i+=1

print(f"factorial of {num} is : {r}")
