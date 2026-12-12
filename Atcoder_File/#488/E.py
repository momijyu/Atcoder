from itertools import accumulate
n, k = map(int,input().split())
a = list(map(int,input().split()))
#最小平均が出る区間 ~ 最大平均が出る区間でにぶたんをしたい
#配列-xの累積和を取ると数がわかる？
max_v = sum(a)//n
print(max_v)