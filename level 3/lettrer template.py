
name=input("enter your name : ")
letter=f'''
Dear <|name|>
you are selected!
<|date|>
 '''
letter.replace("<|name|>",name)
print(letter.replace("<|name|>",name).replace("<|date|>","1/10/25"))


# Dear kundan managre
# you are selected!  
# 1/10/25