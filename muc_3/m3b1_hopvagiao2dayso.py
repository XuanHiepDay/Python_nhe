from math import *
import sys

t = int(input())
for i in range(t):
    x,y = map(int,input().split())
    c = set(map(int,input().split()))
    d = set(map(int,input().split()))
    hop = c | d
    giao = c & d
    print('%.5f'%(len(giao)/ len(hop)))   