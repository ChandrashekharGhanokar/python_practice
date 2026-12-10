# # Goal: ask for a number n.
# # 1) print the times table of n from 1 to 10
# # 2) say if n is "big" (>= 100), "medium" (>= 10) or "small"
# # 3) count down 3, 2, 1, then print "Go!"

# n = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(n, "x", i, "=", n * i)

# if n >= 100:
#     print("big")
# elif n >= 10:
#     print("medium")
# else:
#     print("small")

# count = 3
# while count > 0:
#     print(count)
#     count-=1
# print("Go!")


# def grade(marks):
#     if marks>=80:
#         return "A"
#     elif marks>=60:
#         return "B"
#     elif marks>=35:
#         return "C"
#     else:
#         return "Fail"

# assert grade(85) == "A"
# assert grade(65) == "B"
# assert grade(40) == "C"
# assert grade (80) == "A"

# marks=int(input("Enter a number:"))
# print(grade(marks))


# def add_even(n):
#     total=0
#     for i in range(1,n+1):
#         if i%2==0:
#             total+=i
#         else:
#             continue
#     return total

# assert add_even(5) == 6
# assert add_even(10) == 30

# print(add_even(3))

def pin_checker(pin):
    correct_pin="4321"
    attempt=1
    while attempt<4:
        pin=input("Enter your PIN: ")
        if pin==correct_pin:
            return "Welcome"
        else:
             
             print(f"Enter correct pin, remaining attermts are {3-attempt}")
        attempt+=1

    return "Card blocked"



print(pin_checker(1234))
    