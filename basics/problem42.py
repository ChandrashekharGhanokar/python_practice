email=input("Enter a email is:")
l=[]

for i in email:
    if i=="@":
        break
    l.append(i)

user_name="".join(l)
print(user_name)