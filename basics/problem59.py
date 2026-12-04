
users={}


def user_menu():
    while True:
        user_input=input("""
                            1. Enter 1 to register
                            2. Enter 2 to login
                            3. Enter 3 to Exit
                            
                        """)

        if user_input=="1":
            register()

        elif user_input=="2":
            login()

        else:
            print("Bye")
            break

def register():
    name=input("Enter your name:")
    email=input("Enter your email:")
    password=input("Enter your password:")

    users[email]={"name":name,"password":password}

    print("You have successfully registered")

def login():
    email = input("Enter your email:")
    password = input("Enter your password:")

    if email not in users:
        print("Invalid email. Please register first.")

    elif users[email]["password"] != password:
        print("Invalid password. Enter correct password.")

    else:
        print("Welcome", users[email]["name"])
        print("You have successfully logged in")

menu=user_menu()
