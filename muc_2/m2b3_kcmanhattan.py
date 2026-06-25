from math import *
import sys 

t = int(input())
for i in range(t):
    x = list(map(float,input().split()))
    y = list(map(float ,input().split()))
    if len(x) != len(y):
        print("INVALID")
        continue
    else:
        sum = 0
        for j in range(0,len(x)):   # co the dung tong = sum(abs(a-b)) for a,b in zip(x,y)
            sum += abs(x[j]-y[j])
        print('%.5f'%sum)