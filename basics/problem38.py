try:
    num=int(input("Enter a number:"))
except ValueError:
    print("Enter valid input")
else:
    if num>=0:
        string_num=str(num)
        rev=string_num[::-1]
        print("Reverse of the",num,"is",rev)
    else: 
        temp=-(num)
        string_num=str(temp)
        rev=string_num[::-1]
        print("Reverse of the -",temp,"is","-",rev)
