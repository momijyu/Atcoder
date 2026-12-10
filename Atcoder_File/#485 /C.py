n= int(input())
c= list(map(int,input().split()))
inf = float("Inf")
a, b= [inf], [inf]
cnt = inf
for i in range(1,n):
    if c[i-1] == c[i]:
        cnt += 1
        a.append(cnt)
    else:
        cnt = 1
        a.append(cnt)
#print(a)
cnt = inf
for i in range(n-2, -1, -1):
    if c[i+1] == c[i]:
        cnt += 1
        b.append(cnt)
    else:
        cnt = 1
        b.append(cnt)
#print(b)
b.reverse()
for i in range(n):
    print(min(a[i], b[i]), end= " ")