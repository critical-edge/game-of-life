import random
grid= [
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],

]
n = 0
sample_list = []
while n<409:
    (i,j) = (random.randint(0,31),random.randint(0,31))
    sample_list.append((i,j))
    n+=1
print(sample_list)