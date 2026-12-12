x = input()
ans = 0
if x == "0":
    print(0)
    exit()
if x[0] != "-":
    if x[-1] == "0":
        ans = x[:(len(x)-1)]
    else:
        a = int(x[-2])
        #print(a)
        ans = x[:(len(x)-2)]+ str(a+1)
else:
    ans = x[:(len(x)-1)]
print(ans)