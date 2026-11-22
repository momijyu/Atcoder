from collections import Counter
n = int(input())
a = list(map(int,input().split()))
e = n-1
ac = Counter(a)
ac = dict(ac.items())
#print(ac)
cnt = 1
#print(e)
while e > 0:
    ac[a[e]] -= 1
    i = ac[a[e]]
    #print(i)
    if a[e - 1] != a[e]: 
        cnt += e - i
    #print(ac)
    #print(111,cnt,ac[a[e]],e)
    e -= 1
print(cnt)