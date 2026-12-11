# def average (numbers):
#     total = 0
#     for n in numbers:
#         total += n
#     return total / len(numbers)


# print(average([3]))

# def is_adult(age):
#     if age >= 18:
#         return True
#     else:
#         return False

# print(is_adult(10))

# def report(marks):
#     avg = average(marks)
#     return f"Average: {round(avg, 1)}"

# print(report([70, 80, 90]))

def rectangle_area(length, width=1):
    """Return the area of a rectangle."""
    area = length * width
    return area


assert rectangle_area(5, 3) == 15
assert rectangle_area(4) == 4
assert rectangle_area(width=2, length=10) == 20

# length = float(input("Enter the length: "))
# width = float(input("Enter the width: "))
# print(rectangle_area(length, width))


def min_max(numbers):
    """Return the smallest and largest numbers in a list."""
    if len(numbers) == 0:
        raise ValueError("list is empty")

    smallest = numbers[0]
    largest = numbers[0]
    for n in numbers:
        if n < smallest:
            smallest = n
        if n > largest:
            largest = n
    return smallest, largest


assert min_max([4, 9, 1, 7]) == (1, 9)
assert min_max([-5, -2, -8]) == (-8, -2)
assert min_max([6]) == (6, 6)



def bill_split(total, friends, tip_percent=0):
    """Return each person's share of the bill, including the tip."""
    if friends < 1:
        raise ValueError("Friends must be at least 1")

    actual_total = total + (tip_percent / 100) * total
    return round(actual_total / friends, 2)


assert bill_split(1000, 4, 10) == 275
assert bill_split(500, 1) == 500
assert bill_split(total=300, friends=3, tip_percent=10) == 110

share = bill_split(300, 3, 10)
print(f"Bill per person is {share}")
