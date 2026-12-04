string=input("Enter a string:")
count=0

for i in string:
    if i in "aeiouAEIOU":
        count+=1

print("The no of vowels present in",string,"are:",count)

