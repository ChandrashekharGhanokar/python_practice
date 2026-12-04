num=int(input("Enter a three digit number:"))

third_digit=num%10
num//=10
second_digit=num%10
num//=10
first_digit=num%10

addition_of_square=first_digit**2+second_digit**2+third_digit**2
print("The addition of square of three digit is:",addition_of_square)