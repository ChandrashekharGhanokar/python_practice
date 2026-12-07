
def milk_cost(radius, height):
    volume = 3.14 * radius * radius * height
    litre = volume / 1000
    cost = litre * 40
    return cost

assert round(milk_cost(10, 10), 2) == 125.6


radius = float(input("Enter the radius of the cylinder: "))
height = float(input("Enter the height of the cylinder: "))

result = milk_cost(radius, height)

print("The cost of the cylinder is:", round(result,2))
