first_num=int(input("Enter the first number:"))
second_num=int(input("Enter the second number:"))
product=0

while first_num>0:
    product+=second_num
    first_num-=1

print("The product of two numbers is:",product)