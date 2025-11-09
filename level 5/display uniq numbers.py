a=list(map(int,input("enter 8 number : ").split(" ")))
b=[]
for i in range(len(a)):
    for j in range(i,len(a)):
        if a[i] not in b:
            b.append(a[i])
print(b)