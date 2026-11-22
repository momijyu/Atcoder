n = int(input())
a = list(map(int,input().split()))
ch = False
minv = 10
for i in a:
    if minv > i:
        minv = i
    if i == 9:
        ch = True
if ch == False:
    print(-1)
else:
    print(minv)