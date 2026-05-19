print("--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---")

name = input("Nhập tên bệnh nhân: ")
if name.strip() == "":
    print("Lỗi: Tên bệnh nhân không được để trống.")
    exit()

age = int(input("Nhập tuổi bệnh nhân: "))
if age < 0 or age > 120:
    print("Lỗi: Tuổi không hợp lệ.")
    exit()

if age < 6:
    print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
elif age >= 80:
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")
else:
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")