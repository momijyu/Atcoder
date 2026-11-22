n = int(input())
ans = 0
x = 1000
while x <= n:
    ans += n -x +1
    x *= 1000

print(ans)