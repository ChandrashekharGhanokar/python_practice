

l = input("Enter a list: ")
numbers =[ int(i) for i in l.split(",")]
s = set(numbers)
print(s)