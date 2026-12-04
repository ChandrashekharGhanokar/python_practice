first_person=int(input("Enter the first person's age:"))
second_person=int(input("Enter the second person's age:"))
third_person=int(input("Enter the third person's age:"))

if first_person>second_person and first_person>third_person:
    print("The fist person is the oldest.")
elif second_person>first_person and second_person>third_person:
    print("The second person is the oldest.")
elif third_person>first_person and third_person>second_person:
    print("The third person is the oldest.")
else:
    print("There is a tie for the oldest age.")