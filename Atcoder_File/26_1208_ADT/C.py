h, w = map(int,input().split())
print("#"*w)
for i in range(1, h-1):
    print("#",end = "")
    print("."*(w-2), end = "")
    print("#",end = "\n")
print("#"*w)