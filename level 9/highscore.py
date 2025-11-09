import random
score=random.randint(1,10)
print(score)
o=open(r"level 9\highscore.txt")
highscore=o.readline()
o.close()
if highscore.strip()=="":
    o=open(r"level 9\highscore.txt","a+")
    o.write(str(score)+"\n")
    o.close()
else:
    highscore=int(highscore)

    if highscore<=score:
        o=open(r"level 9\highscore.txt","w")
        o.write(str(score)+"\n")
        o.close()
    else:
        o=open(r"level 9\highscore.txt","w")
        o.write(str(highscore)+"\n")
    o.close()