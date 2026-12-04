num=int(input("Enter a number:"))

if num%6==0:
    print("The number is divisible by 3 and 6")
elif num%3==0:
    print("The number is divisible by 3 only")
else:
    print("The number is not divisible by 3 and 6")