num=int(input("Enter a three digit number:"))

third_digit=num%10
num=num//10
second_digit=num%10
num=num//10
first_digit=num%10

sum_of_digits=first_digit+second_digit+third_digit
print("The sum of the digits is:", sum_of_digits)