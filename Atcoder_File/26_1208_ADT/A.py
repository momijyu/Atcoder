a = list(map(int,input().split()))
b = [0]*4
cnt = 0
for i in range(len(a)):
    for j in range(i+1, len(a)):
        #print(i, j)
        if b[i] != 0:
            continue
        if a[i] == a[j]:
            if b[j] == 0:
                b[i] += 1
                b[j] += 1
                cnt += 1
                #print(i, j)
print(cnt)