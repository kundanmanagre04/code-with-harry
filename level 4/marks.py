a=list(input("enter a 6 subject marks : ").split(" "))
a.sort(key=None,reverse=False)
print(a)
# this is a sorted list
print(type(a))
b=tuple(a)
print(type(b))