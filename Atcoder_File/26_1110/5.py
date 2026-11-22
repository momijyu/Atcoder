s = input()
target = "chokudai"
mod = 10**9 + 7
cho = [0] * 9
cho[0] = 1

for i in s:
    for j in range(8):
        if i == target[j]:
            cho[j+1] = (cho[j+1] + cho[j]) % mod
#print(cho)
print(cho[8])