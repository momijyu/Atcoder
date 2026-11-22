#https://kenkoooo.com/atcoder/#/contest/show/0e0e8b2d-2ae7-4913-883f-685e9c4ea11f?activeTab=Standings
n = input()
a = list(map(int,input().split()))
ans = 0
for i in a:
    if i > 10:
        ans += i-10
print(ans)