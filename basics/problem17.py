num=int(input("Enter a three digit number:"))
temp_num=num

third_digit=num%10
num//=10
second_digit=num%10
num//=10
first_digit=num%10

total=first_digit**3+second_digit**3+third_digit**3

if temp_num==total:
    print("The given three digit number is armstrong number")
else:
    print("The given three digit number is not armstrong number")

