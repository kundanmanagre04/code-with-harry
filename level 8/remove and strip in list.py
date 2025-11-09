def remover(a,b):
    b=b.strip()
    new=[]
    for i in a:
        if i.strip()!=b:
            new.append(i.strip())
    return new
words=["apple","banan","orange","banana","grapes","kivi"]
print(words)
remove=input("enter  a name to removes in list : ")
print(remover(words,remove))
# aage ke space hatane ke liye strip() use hota hai