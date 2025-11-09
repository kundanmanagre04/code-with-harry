o=open(r'C:\Users\Natrax co\Desktop\harr py\level 9\file.txt')
story=o.read()
if "twinkle" in story.lower():
    print("yes")
else:
    print('no')
o.close()