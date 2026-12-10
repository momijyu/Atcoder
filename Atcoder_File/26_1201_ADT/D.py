def tannsaku(ans, i, j, x):
    for a in range(-x, x + 1):
        for dy in range(-x, x + 1):
            if abs(a) + abs(dy) <= x:
                ni = i + a
                nj = j + dy
                if 0 <= ni < r and 0 <= nj < c:
                    ans[ni][nj] = "."

r, c = map(int, input().split())
b = []
for i in range(r):
    ba = list(input())
    b.append(ba)

ans = [i[:] for i in b]
for i in range(r):
    for j in range(c):
        if b[i][j] != "." and b[i][j] != "#":
            tannsaku(ans, i, j, int(b[i][j]))

for i in ans:
    print("".join(i))