def generate_table(n):
    tab=''
    for i in range(1,11):
        tab+=f"{n} X {i} = {n*i}\n"
        with open(fr"level 9\tabels/table_of_{n}","w") as f:
            f.write(tab)


for i in range(1,4):
    generate_table(i)