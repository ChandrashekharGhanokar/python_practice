for i in  range(100,1000):
    temp=i
    first_digit=i%10
    i//=10
    second_digit=i%10
    i//=10
    third_digit=i%10
    total=first_digit**3+second_digit**3+third_digit**3
    if total==temp:
        print(temp)