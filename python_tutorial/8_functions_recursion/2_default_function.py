# built in function

# 1. print()
# 2. len()
# 3. type()
# 4. range()

print("rohit patil")

#    (function) def print(
#    *values: object,
#    sep: str | None =
#    end: str | None = "\n",
#    file: SupportsWrite[str] | None = None,
#    flush: Literal [False] = False
#    ) -> None

# default in function print()
# sep = " "
# end = "\n"


# can modify by change the value of sep and end in last of the objects
# sep = " " | sep = "" | sep = "$" | sep = ","
# end = "\n" | end = "" | end = " " | end = '$
print("Rohit","Dnyaneshwar",sep="",end="")
print("dagadu","patil", sep="")


# default parameter
# assigning the default value to the parameter
# which is used when no argument is passed

def cal_prod(b ,a=1): # a is default value para
# default vallue at last
    print(a*b)
    return a*b

cal_prod(1) # one arg passed for b only 