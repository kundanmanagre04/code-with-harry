import random
class Train:
    def book():
        name=input("enter your name : ")
        tic=random.randint(1,50)
        print(f"succesfull book {name} ticket your tickit no {tic}")
    def status():
        n=100
        print(f"seat is avaialble {n}: ")
    def show():
        print("your train coming this platform at 10 a clock")
a=Train
a.status()
a.book()
a.show()