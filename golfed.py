import random
seed = int(input("please enter the seed: (please use same seed for both files) "))
random.seed(seed)
grid= [[False]*34 for _ in range(34)]
n = 0
sample_list = []
while n<409:
    (i,j) = (random.randint(1,32),random.randint(1,32))
    if (i,j) not in sample_list:
        sample_list.append((i,j))
        n+=1
for i in range(1,33):
    for j in range(1,33):
        if (i,j) in sample_list:
            grid[i][j] = True
u=0
while u!=4:
    for i in range(1,33):
        print("".join("*" if grid[i][j] else " " for j in range(1,33)))
    new_grid = [[False]*34 for _ in range(34)]
    for i in range(1,33):
        for j in range(1,33):
            count = sum(grid[i + x][j + y] for x in range(-1, 2) for y in range(-1, 2) if x or y)
            if grid[i][j] and (2<=count<=3) or (not grid[i][j] and count ==3):
                new_grid[i][j] = True
    grid = new_grid
    u+=1