def show(n):
    if (n<0):
        return 1
    print(n)
    show(n-1)
    print ("END")

show(5)

