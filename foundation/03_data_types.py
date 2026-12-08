def to_number(text):
    try:
        return int(text)
    except ValueError:
        try:
            return float(text)
        except ValueError:
            return None
        
assert to_number("10.5") == 10.5
assert to_number("45") == 45
assert to_number("abc") is None
assert to_number("-7") == -7

text = input("Enter a text: ")
value = to_number(text)

if value is None:
    print(f"{text} is not a number")
else:
    print(f"{text} became {value}, type: {type(value).__name__}")

def get_number(prompt):
    while True:
        value = to_number(input(prompt))
        if value is None:
            print("Please type a number.")
        else:
            return value


while True:
    total = get_number("Bill total: ")
    if total > 0:
        break
    print("Bill total must be more than 0.")

while True:
    friends = get_number("Number of friends: ")
    if friends > 0 and type(friends) == int:
        break
    print("Number of friends must be a whole number more than 0.")

share = total / friends
print(f"Each person pays Rs {round(share, 2)}")



