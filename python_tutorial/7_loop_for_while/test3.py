base = int(input("Enter number : "))
n = base
n2 = base
base2 = base
r = 0
for i in range(0, base + 1):
    a = " "*n
    b = (f'{r}')*i
    c = (f'{r}')*(i-1)
    print(f'{a}{b}{c}')
    n= n-1
    r+=1

for i in range(0, base2 + 1):
    a = " "*i
    b = (f'{r}')*n2
    c = (f'{r}')*(n2-1)
    print(f'{a}{b}{c}')
    n2 = n2-1
    r+=1