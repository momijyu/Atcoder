s = input()
se = set()
for i in s:
    if i not in se:
        se.add(i)
print(*se, sep = "")