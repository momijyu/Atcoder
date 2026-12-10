a, b = map(int, input().split())
if a * 2 <= b:
    print(-1)
else:
    cnt = 1
    tol = a
    while tol < b:
        cnt += 1
        a /= 2
        tol += a
    print(cnt)