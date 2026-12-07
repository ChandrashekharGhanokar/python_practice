name= input("Enter your name:")
try:
    age= int(input("Enter your Age:"))
    #print("Hello",name,"next year you will be",age+1,"years old")
    print(f"Hello {name} next year you will be {age+1} years old")
except ValueError:
    print("This is not a whole number")
