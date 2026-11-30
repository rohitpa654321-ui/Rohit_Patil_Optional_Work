# Write a program to print length of a list (list the parameter)

cities = ["Jamner","Jalgaon","Delhi","Mumbai","Nagpur","Pune","Srinagar"]
heroes = ["Bachhanji","Akshay","Mithun","Manoj Kumar","Shushant"]

def print_list(list):
    print(len(list))


# Write a program to print elements of the list in one line (list the parameter)

def print_list1(list):
    for item in list:
        print(item,end=" ")


print_list(heroes)
print_list1(cities)