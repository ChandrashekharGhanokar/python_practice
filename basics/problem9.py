first_angle=float(input("Enter a first angle:"))
second_angle=float(input("Enter a second angle:"))
third_angle=float(input("Enter a thrid angle:"))

if first_angle+second_angle+third_angle==180 and first_angle>0 and second_angle>0 and third_angle>0:
    print("The triangle is valid")
else:
    print("The triangle is not valid")