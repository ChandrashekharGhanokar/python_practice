a={"A":40,"B":20,"C":10,"D":50}

max_value=max(a.values())
min_value=min(a.values())

for i in a:
    if a[i]==max_value:
        print(a[i])
        break
for j in a:
    if a[j]==min_value:
        print(a[j])
        break
a[i]=min_value
a[j]=max_value

print(a)