def find_distance(x1, y1, x2, y2):
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

# checks: known answers, run automatically every time
assert find_distance(0, 0, 3, 4) == 5      # the 3-4-5 triangle
assert find_distance(2, 2, 2, 2) == 0      # same point, so distance 0
assert find_distance(1, 1, 4, 5) == 5      # 3 across, 4 up, so also 5

x1 = float(input("Enter x of point 1: "))
y1 = float(input("Enter y of point 1: "))
x2 = float(input("Enter x of point 2: "))
y2 = float(input("Enter y of point 2: "))

print("The distance between the two points is:", find_distance(x1, y1, x2, y2))
