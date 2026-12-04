string=input("Enter a string:")

char=input("Enter a string:")

l=[]



for i in string:
    if i==char:
        continue
    l.append(i)

print("".join(l))