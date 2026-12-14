from random import*
seed(0)
g=[[0]*34 for _ in range(34)]
n=0
while n<409:
 i,j=randint(1,32),randint(1,32)
 if not g[i][j]:
  g[i][j]=1
  n+=1
for _ in range(4):
 for i in range(1,33):
  print("".join("*" if g[i][j] else " " for j in range(1,33)))
 G=[[0]*34 for _ in range(34)]
 for i in range(1,33):
  for j in range(1,33):
   count=sum(g[i+x][j+y] for x in (-1,0,1) for y in (-1,0,1))-g[i][j]
   if g[i][j] and count==2 or count==3:
    G[i][j]=1
 g=G