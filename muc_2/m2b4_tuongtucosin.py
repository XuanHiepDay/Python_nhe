from math import *
import sys

t = int(input())

for i in range(t):
    a = list(map(float, input().split()))
    b = list(map(float, input().split()))

    if len(a) != len(b):
        print("INVALID")
        continue
    else:
        tu = 0
        mau = 1
        s1 = 0
        s2 = 0
        res = 0
        for j in range(len(a)):
            tu += a[j]*b[j]
            s1 += (a[j]**2)
            s2 += (b[j]**2)
        mau = sqrt(s1) * sqrt(s2)
        if mau == 0:
            print("INVALID")
        else :
            res = tu/mau
            print('%.5f' % res)
    