
# example of break
for i in range(1,11):
    if i == 6:
        break # break the loop
    print(i)

print()
print("..................................\n")

# example of continue
for i in range(1,11):
    if i % 2 == 0:
        continue # skip the current iteration
    print(i)

print("..................................\n")


# example of continue
i = 0
while i <= 5:
    if (i == 3):
        i += 1
        continue # skip the down all iteration
    
    print(i)
    i += 1