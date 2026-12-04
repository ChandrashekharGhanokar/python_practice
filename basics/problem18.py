num=int(input("Enter a four digit number:"))
temp_num=num

fourth_digit=num%10
num//=10
third_digit=num%10
num//=10
second_digit=num%10
num//=10
first_digit=num%10

total=first_digit**4+second_digit**4+third_digit**4+fourth_digit**4

if temp_num==total:
    print("The given four digit number is narcissistic number")
else:
    print("The given four digit number is not narcissistic number")