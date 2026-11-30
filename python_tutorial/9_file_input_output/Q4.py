# from a file containing numbers seperated by comma, print the count of even number.

with open("note.txt","r") as f:
    data = f.read()
    print("\n",data)

# { num = ""
# for i in range(len(data)):
#     if (data[i] == ","):
#         print(num)
#         num =""
#     else:
#         num+=data[i]
# }

count_even = 0
count_odd = 0
nums = data.split(",")
print("\n",nums,"\n..................\n")

for val in nums:
    if(int(val) % 2 == 0):
        print(val,end =" , ")
        count_even += 1
    else :
        count_odd += 1
print()
print("\ncount_even : ",count_even)
print("count_odd : ",count_odd)