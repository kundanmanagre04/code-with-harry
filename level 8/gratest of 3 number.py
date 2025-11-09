def greatest(a,b,c):
    if a>b and a>c:
        print(f'this is a largest number {a}')
    elif b>a and b>c:
        print(f'this is a largest number {b}')
    else:
        print(f'this is a largest number {c}')  
a=int(input("enter a number : "))
b=int(input("enter a number : "))
c=int(input("enter a number : "))
greatest(a,b,c)