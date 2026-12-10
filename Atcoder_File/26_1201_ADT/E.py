n, x = map(int,input().split())
ab = []
p = {0}
for i in range(n):
    a, b = map(int,input().split())
    ab.append((a, b))
    s = set()
    for i in p:
        if a+ i <= x:
            s.add(a+i)
        if b+ i <= x:
            s.add(b+i)
    p = s
    #print(s)
            
#print(ab)
#print(p)
if x in p:
    print("Yes")
else:
    print("No")