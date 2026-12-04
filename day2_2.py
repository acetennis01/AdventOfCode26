with open("input2.txt", "r") as file:
    items = file.readline().strip()

val = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}

#items = "rybryb"

for char in items:
    if char in val:
        val[char] += 1



r = val['r']
o = val['o']
y = val['y']
g = val['g']
b = val['b']
v = val['v']

score = 6 * r
gap = 0

if v > 0:
    score += (5 - gap) + 6 * (v - 1)
    gap = 0
else:
    gap += 1

if b > 0:
    score += (5 - gap) + 6 * (b - 1)
    gap = 0
else:
    gap += 1

if g > 0:
    score += (5 - gap) + 6 * (g - 1)
    gap = 0
else:
    gap += 1

if y > 0:
    score += (5 - gap) + 6 * (y - 1)
    gap = 0
else:
    gap += 1

if o > 0:
    score += (5 - gap) + 6 * (o - 1)
    gap = 0
else:
    gap += 1

print(score)
