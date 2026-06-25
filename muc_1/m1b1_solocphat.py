from math import *

t = int(input())
for i in range(t):
    n = input().strip()  # Đọc vào dưới dạng chuỗi
    if n.endswith("668"):
        print("YES")
    else:
        print("NO")
