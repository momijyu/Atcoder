n = int(input())
nums = list(input())
#print(n,nums)
cnt_1 = nums.count("1")
#尺取り形式で一番固まっている点に近づければ良さそう？んで、それに含まれるcnt_1 - "1の数"?
j = cnt_1
nm = nums[0:cnt_1].count("1")
ans = nm
for i in range(1,n-cnt_1):

    if nums[i-1] == "1":
        nm -= 1
    if nums[j] == "1":
        nm += 1
    j += 1
    #print(nm, i, j)
    if nm > ans:
        ans = nm
print(cnt_1-ans)