while True:
    menu=input("""Press the follwoing key in order to perform the following operations:
                    1.CM to Feet
                    2.KM to Miles
                    3.USD to INR
                    4.Exit      
                        """)
    if menu=="1":
        cm=float(input("Enter the valuse in cm:"))
        feet=cm/30
        print("The value in feet is:",feet)

    elif menu=="2":
        km=float(input("Enter the value in km:"))
        miles=km/1.609
        print("The value in miles is:", miles)

    elif menu=="3":
        usd=float(input("Enter the value in USD:"))
        inr=usd*82.74
        print("The value in INR is:",inr)

    elif menu=="4":
        print("Thank you for using the converter")
        break

    else:
        print("Invalid input")
