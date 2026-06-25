from math import *

t = int(input())
for i in range(t):
    a,b = map(int,input().split())
    
    tich = a * b
    for j in range(1,11):
        sum = a**j + b**j
        if sum % tich == 0:
            print("YES")
            break
    else:
        print("NO")
        