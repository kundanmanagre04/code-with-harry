s=input("enter a name : ")
a=s[len(s)::-1]
if s==a:
    print(f"this is a palindrom string : {a}")
else:
    print(f"this is not a palindrom string :{a} ")