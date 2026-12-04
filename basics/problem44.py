string=input("Enter a string:")
char=input("Enter a character:")

count=0

for i in string:
    if i==char:
        count+=1

print("The frequency of",char," in the",string,"is :",count,"times.")