first_num=int(input("Enter the first number:"))
second_num=int(input("Enter the second number:"))
hcf=1

for i in range(1,second_num+1):
    if first_num%i==0 and second_num%i==0:
        hcf=i

print("The HCF of the given two numbers is:",hcf)