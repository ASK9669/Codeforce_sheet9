n, m, q = map(int, input().split())

grid = [['.' for j in range(m)] for i in range(n)]

for _ in range(q):
    r1, c1, r2, c2, ch = input().split()

    r1 = int(r1)
    c1 = int(c1)
    r2 = int(r2)
    c2 = int(c2)

    for i in range(min(r1, r2) - 1, max(r1, r2)):
        for j in range(min(c1, c2) - 1, max(c1, c2)):
            grid[i][j] = ch

for row in grid:
    print(''.join(row))