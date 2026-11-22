n,q = map(int,input().split())
l = [0, 0] +list(map(int,input().split()))
r = [0] + list(map(int,input().split()))
rmin = r.copy()
lmin = l.copy()
m = rmin[1]
for i in range(1, n):
    if rmin[i] < m:
        m = rmin[i]
    else:
        rmin[i] = m
#m= lmin[1] #?????????
m = lmin[n]
for i in range(n, 1, -1):
    if lmin[i] < m:
        m = lmin[i]
    else:
        lmin[i] = m
#print(rmin, lmin)

for i in range(q):
    s, t = map(int,input().split())
    if s > t:
        ans = l[s]
        if s < n:
            ans= (min(ans, r[s] + lmin[s+ 1]))
    else:
        ans = r[s]
        if s > 1:
            ans= min(ans, l[s] + rmin[s- 1])
    print(ans)