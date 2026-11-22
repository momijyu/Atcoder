n, m = map(int,input().split())
s = []
for i in range(n):
    sa = list(input())
    s.append(sa)
#print(s)
for i in range(n):
    if s[i] == ["x"]*m:
        print("Faucet",i+1)
        exit()
for i in range(m):
    if s[0][i] == "x":
        print("Drain", i+1)
     