import random
print('''welcome to snack water game ''')
a={1:"snack",-1:"water",0:"gun"}
print(a)
you=int(input("enter a number : "))
you=a[you]
com=random.randint(-1,1)
com=a[com]
print(you)
print(com)
if you=="snack" and com=="water":
    print("you won game ")
elif you=="snack" and com=="gun":
    print("you loose game ")
elif you=="water" and com=="snack":
    print("you loose game")
elif you=="water" and com=="gun":
    print("you won game")
elif you=="gun" and com=="snack":
    print("you won game ")
elif you=="gun" and com=="water":
    print("you loose game ")
else:
    print("draw the game")