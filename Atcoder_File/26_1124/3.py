s = input()
se= set()

for i in s:
    if i == ")" or i == "(":
        if i == ")":
            se = set()
    elif i not in se:
        se.add(i)
    else:
        print("No")
        exit()
print("Yes")