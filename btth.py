import math

# 4.1. Nhập số lượng nhân viên
so_luong_nv = int(input("Nhập số lượng nhân viên: "))
print()  # Dòng trống giống mẫu

# Vòng lặp chính chạy qua từng nhân viên
for i in range(so_luong_nv):
    
    # 4.2. Nhập thông tin nhân viên
    ten = input("Nhập tên nhân viên: ")
    so_ngay_lam = int(input("Nhập số ngày làm: "))

    # 4.3. Kiểm tra dữ liệu hợp lệ (từ 0 đến 22)
    if so_ngay_lam < 0 or so_ngay_lam > 22:
        print("Dữ liệu không hợp lệ")
        print()  # Dòng trống
        continue  # Bỏ qua nhân viên này, nhảy sang vòng lặp tiếp theo

    # 4.4. Kiểm tra nhân viên nghỉ toàn bộ tháng
    if so_ngay_lam == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        print()  # Dòng trống
        continue  # Bỏ qua nhân viên này, nhảy sang vòng lặp tiếp theo

    # 4.5. Hiển thị biểu đồ ngày làm việc bằng VÒNG LẶP LỒNG NHAU (NESTED LOOP)
    print(ten + ": ", end="")
    
    hang = 0
    while hang < 1:  # Vòng lặp ngoài: kiểm soát số hàng (chỉ có 1 hàng)
        cot = 0
        while cot < so_ngay_lam:  # Vòng lặp trong: in dấu * theo số ngày làm (số cột)
            print("*", end="")
            cot = cot + 1  # Tăng biến đếm cột
        hang = hang + 1  # Tăng biến đếm hàng
    print()  # Xuống dòng sau khi in xong toàn bộ dấu *

    # 4.6. Thống kê mức độ làm việc
    if so_ngay_lam >= 18:
        print("Làm việc chăm chỉ")
    elif so_ngay_lam < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")
        
    print()  # Dòng trống phân cách các nhân viên giống giao diện mẫu