num=int(input("Enter a number:"))
fact=1

for i in range(1,num+1):
    fact*=i

print("The factorial of the given number is:",fact)

num=int(input("Enter a number:"))
fact=1

while num>0:
    fact*=num
    num-=1

print("The factorial of the given number is:",fact)