import random
seed = int(input("please enter the seed: (please use same seed for both files) "))
random.seed(seed)

grid= [[0]*32 for _ in range(32)]
n = 0
sample_list = []
while n<409:
    (i,j) = (random.randint(0,31),random.randint(0,31))
    if (i,j) not in sample_list:
        sample_list.append((i,j))
        n+=1
#displaying onto console using a listed 2D loop
for i in range(0,32):
    for j in range(0,32):
        if (i,j) in sample_list:
            grid[i][j] = True
        else:
            grid[i][j] = False
u=0
while u!=4:
    for i in range(32):
        line= ""
        for j in range(32):
            if grid[i][j]:
                line+="*"
            else:
                line+=" "
        print(line)

    new_grid =[[0]*32 for _ in range(32)]

    #checking algorithms
    for i in range(0,32):
        for j in range(0,32):
                count = 0
                for x in range(-1,2):
                    for y in range(-1,2):
                        if 0 <= i + x < 32 and 0 <= j + y < 32:
                            if (x,y) == (0,0):
                                pass
                            else:
                                if grid[i+x][j+y]:
                                    count+=1
                if grid[i][j] and (2<=count<=3):
                    new_grid[i][j] = True
                elif not grid[i][j] and count ==3:
                    new_grid[i][j] = True
                else:
                    new_grid[i][j] = False

    grid = new_grid
    u+=1