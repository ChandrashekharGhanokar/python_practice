n=int(input("Enter nth term:"))
total=0

for i in range(1,n+1):
    num=i
    fact=1
    while i>0:
        fact*=i
        i-=1
    ans=(num/fact)

    total+=ans
print(total)

    