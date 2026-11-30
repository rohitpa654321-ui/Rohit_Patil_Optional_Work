# seaarch the word "learning" exists or not.
#  

with open("practice.txt", "r") as f:
    data = f.read()

word = data.count("learning")

if word > 0 :
    print(f"word exists : {word}")

with open("practice.txt","r") as f:
    data = f.read()
    
    print("at index : ",data.find("learning"))
    print("at index : ",data.rfind("learning"))