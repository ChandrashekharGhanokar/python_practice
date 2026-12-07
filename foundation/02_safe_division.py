while True:
    try:
        a = float(input("Enter a first number:"))
        b = float(input("Enter a second number:"))
        div = a/b
    except ValueError:
        print("Please type a number:")

    except ZeroDivisionError:
        print("The value of b should not be zero")
    else:
        print(div) 
        break