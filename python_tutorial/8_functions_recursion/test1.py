import random


def print_hello():
    name = random.randint(1,100)
    p = type(name)
    a = str(name)
    print(name,type(a),p,sep="\n")
 
(print_hello())