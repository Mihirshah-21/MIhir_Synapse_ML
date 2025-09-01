grid = [
 [1,0,0,0,1],
 [1,0,1,1,1],
 [1,1,0,1,1],
 [1,0,1,1,0],
 [0,1,0,1,1]
]
n = len(grid)
m = 3
half = m//2
best_damge =0
coordinate = None
for i in range (n):
    for j in range(n):
        if grid[i][j]==0:
            continue
        
        damage =0
        for x in range(i-half, i+half+1):
            for y in range(j-half, j+half+1):
                if 0 <= x < n and 0 <= y < n and grid[x][y] == 1:
                    damage += 1
        if damage > best_damge:
            best_damge = damage
            coordinate=(j,i)
if coordinate:
    print("Best bomb drop at:", coordinate)
    print("Max islands destroyed:", best_damge)
else:
    print("-1")
