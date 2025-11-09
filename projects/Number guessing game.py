from random import randint
print("welcome to guess the number game be0tween 1 to 50 : ")
com=randint(1,50)
guess=0
while True:
    you=int(input("enter your number to you guess : "))
    if com>you:
        print(f"Higher number please : ")
        guess+=1
    elif com<you:
        print(f"lower number please : ")
        guess+=1
    elif com==you:
        print(f"you won your guseeing No.{you} and computer guess No.{com} and you guess in attempt {guess}")
        break
    else:
        print("somthing fault accure")