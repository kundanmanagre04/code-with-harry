a=list(map(int,input("enter 3 subject marks : ").split(" ")))
total=sum(a)
count=0
for i in a:
    if i>=33:
        count+=1
    else:
        count=0
if count==3:
    if total>=120:
        print("pass")
    else:
        print("fail")
else:
    print("fail")