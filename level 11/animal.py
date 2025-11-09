class animal :
    def dis():
        print("this is animal class")

class pets(animal):
    def name():
        print("cat,is pets")

class dog(pets):
    def bark():
        print("bhou bhou")

a=dog
a.bark()
a.name()
a.dis()