a=tuple(map(int,input("enter a number : ").split(" ")))
count=0
for i in a:
    if i==0:
        count+=1
print(count)

# this is count the zeros in 
print(a.count(0))
# this is also count the zero