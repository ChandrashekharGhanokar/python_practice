total_heads=int(input("Enter the total number of heads:"))
total_legs=int(input("Enter the total number of legs:"))

no_of_chickens=(4*total_heads-total_legs)/2
no_of_dogs=total_heads-no_of_chickens

print("The number of chickens is:",no_of_chickens)
print("The number of dogs is:",no_of_dogs) 