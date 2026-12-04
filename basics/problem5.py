num=int(input("Enter a four digit number:"))
temp_num=num

fourth_digit=num%10
num=num//10
third_digit=num%10
num=num//10
second_digit=num%10
num=num//10
first_digit=num%10

reverse_num=fourth_digit*1000+third_digit*100+second_digit*10+first_digit

if str(temp_num)==str(reverse_num):
    print("The number is Palindrome")

else:
    print("The number is not Palindrome")
