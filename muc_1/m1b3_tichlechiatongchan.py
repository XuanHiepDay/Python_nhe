from math import *

t = int(input())
for i in range(t):
    n = input().strip()
    tong_chan = 0
    tich_le = 1
    co_so_le_khac_0 = False  # Cờ kiểm tra xem có số lẻ nào khác 0 không

    for j in range(0, len(n), 2):
        tong_chan += int(n[j])

    for j in range(1, len(n), 2):
        digit = int(n[j])
        if digit != 0:
            tich_le *= digit
            co_so_le_khac_0 = True

    if not co_so_le_khac_0:  # Nếu tất cả vị trí lẻ đều là số 0 thì tích bằng 0
        tich_le = 0

    if tong_chan == 0:
        print("INVALID")
    else:
        res = tich_le / tong_chan
        print("%.6f" % res)