string=input("Enter a string:")
string=string.split()
l=[]

for i in string:
    capital=i[0].upper()+i[1:]
    l.append(capital)

print(" ".join(l))
