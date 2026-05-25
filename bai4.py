# Input:
# registration_count -> int
# registration_data -> str

# Output:
# In thông tin đã chuẩn hóa hoặc thông báo lỗi

# Xử lý:
# strip xóa khoảng trắng
# split("|") tách dữ liệu
# title(), upper(), lower() chuẩn hóa dữ liệu
# kiểm tra đủ 4 phần, email có @, mã học viên >= 5 ký tự

quantity = int(input("Nhập số lượng phiếu đăng ký: "))

if quantity <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(quantity):
        print(f"\n--- Phiếu {i + 1} ---")
        sign_up = input("Nhập thông tin đăng ký: ")

        fields = sign_up.split("|")

        if len(fields) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        name = fields[0].strip()
        course = fields[1].strip()
        id = fields[2].strip()
        email = fields[3].strip()

        name = name.title()
        course = course.title()
        id = id.upper()
        email = email.lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm = id + "_" + course.upper().replace(" ", "-")

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên  : {name}")
        print(f"Khóa học  : {course}")
        print(f"Mã học viên: {id}")
        print(f"Email     : {email}")
        print(f"Mã xác nhận: {confirm}")