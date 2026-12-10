from collections import deque

def bfs(s):
    q = deque()
    q.append((s[0], s[1], 1))
    visited[s[0]][s[1]] = True
    while q:
        x, y, cnt = q.popleft()
        if x == n-1 and y == n-1:
            return cnt
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx = x + dx
            ny = y + dy
            if not (0 <= nx < n and 0 <= ny < n):
                continue
            if visited[nx][ny]:
                continue
            if cnt % 2 == 0:
                if grid[nx][ny] <= grid[x][y]:
                    continue
            else:
                if grid[nx][ny] >= grid[x][y]:
                    continue
            visited[nx][ny] = True
            q.append((nx, ny, cnt+1))
n = int(input())
grid = []

for i in range(n):
    ai = list(map(int, input().split()))
    grid.append(ai)
visited = [[False]*n for _ in range(n)]
ans = bfs((0, 0))
if ans is None:
    print(-1)
else:
    print(ans)