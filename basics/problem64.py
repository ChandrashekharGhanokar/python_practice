s=input("Enter a string:")

upper=0
lower=0

d={}

for i in s:
    if i.isupper():
        upper+=1

    elif i.islower():
        lower+=1

d["upper"]=upper
d["lower"]=lower

print(d)