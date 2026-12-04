d1={"a":1,"b":2,"c":3}
d2={"d":4,"e":5,"f":6}

d={}

for i in d1:
    d[i]=d1[i]

for j in d2:
    d[j]=d2[j]

print(d)