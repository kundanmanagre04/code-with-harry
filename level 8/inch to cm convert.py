def inch_cm(a):
    cm=inch*2.54
    return cm

def cm_inch(b):
    inc=b/2.54
    return inc

inch=int(input("enter a inch value to convert into cm : "))
print(inch_cm(inch))
cm=int(input("enter a cm to convert into inch : "))
print(cm_inch(10))