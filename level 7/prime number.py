'''prime number => this number only divisible by 1 or itself called prime number'''
n=int(input("enter a number to check if prime or not : "))
r=0
for i in range(2,n//2):
    if n%i==0:
        r+=1
if n==1:
    print(f"this is not a prime number : {n}")
elif r==0:
    print(f"this is a prime numer : {n}")
else:
    print(f"this is not a prime number : {n}")
