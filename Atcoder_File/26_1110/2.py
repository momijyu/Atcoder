n = list(str(input()))
j = 0
if n.count("0") == len(n):
    print("Yes")
    exit()
while n[-1-j] == "0":
    j += 1
length = len(n) - j
#print(j)
for i in range(length // 2):
    if n[i] == n[-1-j]:
        j += 1
    else:
        print("No")
        exit()

print("Yes")