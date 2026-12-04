num=int(input("Enter a number:"))
count=0
total=0

while num!=0:
    total+=num
    count+=1
    num=int(input("Enter a number:"))
if count>0:
    avg=total/count
    print("The sum of numbers is:",total,"and the average is:",avg)
else:
    print("No numbers were entered.")


    