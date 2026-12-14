from random import*
seed(0)
g=[[0]*34 for _ in range(34)]
n=0;r=range;R=randint
while n<409:
 i,j=R(1,32),R(1,32)
 if not g[i][j]:g[i][j]=1;n+=1
for _ in r(4):
 for i in r(1,33):print("".join("*" if g[i][j] else " " for j in r(1,33)))
 G=[[0]*34 for _ in range(34)]
 for i in r(1,33):
  for j in r(1,33):
   v=g[i][j];c=sum(g[i+x][j+y] for x in (-1,0,1) for y in (-1,0,1))-v
   if v and c==2 or c==3:G[i][j]=1
 g=G