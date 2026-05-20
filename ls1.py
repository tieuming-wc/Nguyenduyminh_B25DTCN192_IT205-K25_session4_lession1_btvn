tong_tien = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
if tong_tien >= 500000:
    giam_gia = tong_tien * 10 / 100
else:
    giam_gia = 0
tong_thanh_toan = tong_tien - giam_gia
print("--- HOA DON THANH TOAN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {int(giam_gia)} VND")
print(f"Tổng tiền khách phải trả: {int(tong_thanh_toan)} VND")