M, D = map(int,input().split())
y, m, d = map(int,input().split())

m += (d//D)
#print(m, (d+1)//D)
d = d%D + 1

y += ((m-1)//M)
m = (m-1)%M +1

print(y,m,d)