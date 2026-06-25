from math import *
import sys 


t = int(input())
for i in range(t):
    s = input().strip()  # nhap chuoi 
    d = int(input()) #do dich
    res = ""
    #data = input().split() neu muon nhap tren cung 1 dong
    #s = data[0]         # Chuỗi cần mã hóa
    #d = int(data[1])    # Độ dịch chuyển

    for char in s:
        vi_tri_cu = ord(char) - ord('A') 
        vi_tri_moi = (vi_tri_cu + d) % 26 
        chu_moi = chr(vi_tri_moi + ord('A')) 
        res += chu_moi
    print(res)