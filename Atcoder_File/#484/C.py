n = int(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))
s = 0
e = n - 1
if a == b:
    print("Yes")
    exit()
while a[s] == b[s]:
    s += 1
while a[e] == b[e]:
    e -= 1
#print(e)
#print(s)
am = a[s : e + 1]
bm = b[s : e + 1]
if (am[1:] == bm[:-1] and am[0] == bm[-1]) or (am[:-1] == bm[1:] and bm[0] == am[-1]):
    print("Yes")
else:
    print("No")