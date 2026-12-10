s = input()
se = set()
stack = [[]]
for i in s:
    if i == "(":
        stack.append([])
    elif i == ")":
        for j in stack.pop():
            #print(se)
            se.remove(j)
    else:
        if i in se:
            print("No")
            exit()
        se.add(i)
        stack[-1].append(i)
        #print(stack)

print("Yes")