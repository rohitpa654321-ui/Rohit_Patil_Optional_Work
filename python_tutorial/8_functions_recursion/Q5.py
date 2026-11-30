# print sum of first to n numbers
def calc_sum(n):
    print(n)
    if (n==1):
        return 1
    return (calc_sum(n-1) + 1 )

print("sum is : ",calc_sum(int(input("Enter number : "))))