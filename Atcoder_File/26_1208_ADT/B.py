n, l, r = map(int, input().split())
a = list(range(1, n + 1))
new_a = a[:l-1] +a[l-1:r][::-1] +a[r:]
print(*new_a)
#print(a[r-1:l-2:-1])