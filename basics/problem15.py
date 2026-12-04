temp=float(input("Enter the temperature in celsils:"))
humidity=float(input("Enter the percentage of humidity:"))

if temp>=30 and humidity>=90:
    print("The weather is hot and humid")
elif temp>=30 and humidity<90:
    print("The weather is hot")
elif temp<30 and humidity>=90:
    print("The weather is cool and humid")
else:
    print("The weather is cool")