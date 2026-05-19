import random

print("--- NHẬP THÔNG TIN BỆNH NHÂN ---")
ten = input("Nhập tên bệnh nhân: ")
gioi_tinh = input("Nhập giới tính: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_dien_thoai = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
trieu_chung = input("Nhập triệu chứng ban đầu: ")
chi_phi = float(input("Nhập chi phí khám: "))

so_ngau_nhien = random.randint(0, 999)
ma_bn = f"BN{nam_sinh}{so_ngau_nhien:03d}"

print("\n--- THẺ BỆNH NHÂN ---")
print(f"Mã BN    : {ma_bn}\n")
print(f"Tên      : {ten} ({type(ten).__name__})")
print(f"Giới tính: {gioi_tinh} ({type(gioi_tinh).__name__})")
print(f"Năm sinh : {nam_sinh} ({type(nam_sinh).__name__})")
print(f"Điện thoại: {so_dien_thoai} ({type(so_dien_thoai).__name__})")
print(f"Email    : {email} ({type(email).__name__})")
print(f"Triệu chứng: {trieu_chung} ({type(trieu_chung).__name__})")
print(f"Chi phí  : {chi_phi} VND ({type(chi_phi).__name__})")