
with open("input3.txt") as f:
    grid = [list(line.strip()) for line in f if line.strip()]


square_S = min(len(grid), len(grid[0]))

count = 0

# for i in range(1, square_S):
#     for x in range(len(grid) - i):
#         for y in range(len(grid[0]) - i):
#             if grid[x][y] == "#" and grid[x + i][y + i] == "#" and grid[x][y + i] == "#" and grid[x + i][y] == "#":
#                 count += 1



for i in range(1, square_S):
    for j in range(0, i):
        for x in range(len(grid) - i):
            for y in range(len(grid[0]) - i):
                if grid[x][y + j] == "#" and grid[x + j][y + i] == "#" and grid[x + i][y + i - j] == "#" and grid[x + i - j][y] == "#":
                    count += 1


print(count)
