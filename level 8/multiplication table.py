def table(n,i=1):
    if i<11:
        print(f"{n} X {i} = {n*i}")
    else:
        return 1
    return table(n,i+1)
    
n=int(input("enter a number : "))
table(n)
# or i in range(1,11):
#     print(f"{n} X {i} = {n*i}")f