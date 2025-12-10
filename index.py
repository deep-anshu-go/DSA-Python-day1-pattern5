# 1
# 2 2
# 3 3 3
# 4 4 4 4


n = 4
row = 0

while(row < n):
    col = 0
    while(col < row+1):
        print(row+1, end=" ")
        col += 1
    print()
    row += 1