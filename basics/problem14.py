p=float(input("Enter the pricipal amount:"))
n=float(input("Enter the number of years:"))
r=float(input("Enter the rate of inerest:"))

compound_interst=p*(1+r/100)**n

interest=compound_interst-p
print("The compound interst is :",interest)