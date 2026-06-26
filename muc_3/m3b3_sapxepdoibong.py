import sys
from math import *
from collections import Counter

class DoiBong:
    def __init__(self, ten, diem, hieu ,ban_thang):
        self.ten = ten
        self.diem = int(diem)
        self.hieu = int(hieu)
        self.ban_thang = int(ban_thang)
    def __str__(self) :
        return f"{self.ten} {self.diem} {self.hieu} {self.ban_thang}"

n = int(input())
ds_doi = []
for i in range(n):
    ten = input()
    thong_tin = input().split()
    diem = thong_tin[0]
    hieu = thong_tin[1]
    ban_thang = thong_tin[2]
    doi = DoiBong(ten, diem, hieu, ban_thang)
    ds_doi.append(doi)
ds_doi.sort(key = lambda x:(x.diem,x.hieu,x.ban_thang),reverse = True)
for doi in ds_doi:
    print(doi)

