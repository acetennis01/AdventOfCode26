# 1 + 1 + 1 + 1 + 1 + 


with open("input2.txt", "r") as file:
    items = file.readline().strip()


val = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

items = "r" + items

step = 0

for i in range(1, len(items)):
    cur = val[items[i]] - val[items[i-1]]

    if cur <=0:
        cur = 6 + cur
    
    step += cur


print(step)


