import sys
from math import *
from collections import Counter

t = int(input())
for i in range(t):
    s = input().strip()
    s = s.lower()
    dem = Counter(s)
    ans = sorted(dem.items(), key = lambda x:(-x[1],x[0]))
    for tu,ts in ans:
        print(f"{tu}:{ts}", end = " ")
    print()