with open(r"level 9\donkey.txt","r+") as f:
    content=f.read()
    if "donkey" in content:
        content=content.replace("donkey","#####")
        f.seek(0)
        f.write(content)
        f.truncate()
    else:
        print("not found")