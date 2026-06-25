from math import *

t = int(input())
for i in range(t):
    n = int(input())
    sum = 0
    dau = 1
    if n % 2 == 0:
        for j in range(2,n+1,2):
            sum += dau *(1/j)
            dau = -dau
    else:
        for j in range(1,n+1,2):
            sum += dau *(1/j)
            dau =-dau
    print('%.5f' %sum) 