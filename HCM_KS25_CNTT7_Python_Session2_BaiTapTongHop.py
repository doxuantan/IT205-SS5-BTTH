# 1. Nhập thông tin bệnh nhân
name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh: "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
base_fee = float(input("Nhập chi phí khám: "))
# 2. Kiểm tra dữ liệu hợp lệ
CURRENT_YEAR = 2026  # Năm hiện tại theo đề bài yêu cầu

if name == "":
    print("Lỗi: Tên không được để trống!")
elif birth_year < 1900 or birth_year > CURRENT_YEAR:
    print("Lỗi: Năm sinh không hợp lệ!")
elif sick_days < 0:
    print("Lỗi: Số ngày bị bệnh phải lớn hơn hoặc bằng 0!")
elif temperature < 30 or temperature > 45:
    print("Lỗi: Nhiệt độ phải nằm trong khoảng 30 đến 45°C!")
elif base_fee <= 0:
    print("Lỗi: Chi phí khám phải lớn hơn 0!")
else:
    # 3. Tính toán thông tin
    age = CURRENT_YEAR - birth_year
    extra_fee = base_fee * 0.1
    total_fee = base_fee + extra_fee

    # 4. Phân loại tình trạng sức khỏe
    if temperature > 38 and sick_days > 3:
        health_status = "Nguy hiểm"
    elif temperature > 38:
        health_status = "Sốt cao"
    elif temperature > 37.5:
        health_status = "Sốt nhẹ"
    else:
        health_status = "Bình thường"

    # 5. Đánh giá mức độ ưu tiên (Cấu trúc lồng nhau - Nested If)
    if health_status == "Nguy hiểm":
        if age > 60:
            priority = "Cấp cứu"
        else:
            priority = "Ưu tiên cao"
    else:
        priority = "Bình thường"

    # 6. Đánh giá mức chi phí (Sử dụng toán tử 3 ngôi - Ternary Operator)
    fee_level = "Cao" if total_fee > 500000 else "Thấp"

    # 7. Hiển thị kết quả ra màn hình
    print("\n" + "="*15 + " KẾT QUẢ ĐÁNH GIÁ " + "="*15)
    print("Tên bệnh nhân:", name)
    print("Tuổi bệnh nhân:", age, "tuổi")
    print("Tình trạng sức khỏe:", health_status)
    print("Mức độ ưu tiên:", priority)
    print("Tổng chi phí khám:", total_fee, "VNĐ")
    print("Mức chi phí:", fee_level)
    print("="*48)