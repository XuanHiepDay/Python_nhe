from math import *
import sys 
from collections import Counter

t = int(input())
for i in range(t):
    s = input().strip()
    s = s.lower().split()
    dem = Counter(s)
    max_cnt = max(dem.values())
    res = []
    for tu in dem:
        ts = dem[tu]
        if ts == max_cnt :
            res.append(tu)
    ans = sorted(res, reverse = False) # nho den lon
    print(f"{ans[0]} {max_cnt}")

#Cach 2:
#t = int(input())
for i in range(t):
    s = input().strip()
    s = s.lower().split()
    dem = Counter(s)
    ans = sorted(dem.items(), key = lambda x:(-x[1],x[0])) # nho den lon
    print(f"{ans[0][0]} {ans[0][1]}")