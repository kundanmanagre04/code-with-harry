n=int(input("enter a number to find factorial : "))
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)

# using while loop
# i=1
# while i<n+1:
#     fact*=i
#     i+=1
# print(fact)