s=input("enter a sentence : ").split(" ")
a=0
for i in range(len(s)):
    for j in range(i+1,len(s)):
        if s[i]==s[j]:
            a+=1
            break
        else:
            pass            
if a==0:
    print("false")
else:
    print("true")