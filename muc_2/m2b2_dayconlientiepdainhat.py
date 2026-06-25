from math import *
import sys

t = int(input())
for i in range(t):
    s = input().strip()
    cnt = 0
    maxN = 0
    doan = False
    for char in s:
        if char == '0':
            cnt +=1
            doan = True
            maxN = max(maxN,cnt)
        else:
            cnt = 0
    if doan == False:
        print(0)
    else: 
        print(maxN)

# C2 : dung split de tach 
t = int(input())
for i in range(t):
    s = input().strip()
    
    # Bước 1: Cắt chuỗi s thành một danh sách các chuỗi con, cắt tại vị trí số '1'
    # Ví dụ: s = "11000100" -> s.split('1') sẽ tạo ra mảng: ['', '', '000', '00']
    cac_mang_khong = s.split('1')
    
    # Bước 2: Khởi tạo biến lưu chiều dài lớn nhất
    chieu_dai_max = 0
    
    # Bước 3: Duyệt qua từng chuỗi con trong danh sách vừa cắt được
    for mang in cac_mang_khong:
        
        # Lấy chiều dài của chuỗi con hiện tại
        chieu_dai_hien_tai = len(mang)
        
        # So sánh và cập nhật chiều dài lớn nhất
        if chieu_dai_hien_tai > chieu_dai_max:
            chieu_dai_max = chieu_dai_hien_tai
            
    # Bước 4: In ra kết quả cuối cùng sau khi đã duyệt xong
    print(chieu_dai_max)