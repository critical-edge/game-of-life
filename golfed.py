from random import*
s=int(input("please enter the seed: (please use same seed for both files) "))
seed(s)
g=[[False]*34 for _ in range(34)]
n=0
while n<409:
    (i,j)=(randint(1,32),randint(1,32))
    if not g[i][j]:
        g[i][j]=True
        n+=1
for _ in range(4):
    for i in range(1,33):
        print("".join("*" if g[i][j] else " " for j in range(1,33)))
    G=[[False]*34 for _ in range(34)]
    for i in range(1,33):
        for j in range(1,33):
            count = sum(g[i+x][j+y] for x in range(-1,2) for y in range(-1,2))-g[i][j]
            if g[i][j] and count==2 or count==3:
                G[i][j]=True
    g=G