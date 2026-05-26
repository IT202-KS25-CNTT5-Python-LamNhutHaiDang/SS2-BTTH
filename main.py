def print_hi(name):
    from datetime import datetime

    # ===== 1. Nhập thông tin =====
    name = input("Nhập tên bệnh nhân: ").strip()
    birth_year = int(input("Nhập năm sinh: "))
    days_sick = int(input("Nhập số ngày bị bệnh: "))
    temp = float(input("Nhập nhiệt độ cơ thể (°C): "))
    cost = float(input("Nhập chi phí khám: "))

    current_year = datetime.now().year

    # ===== 2. Kiểm tra dữ liệu =====
    if (name == "" or
            birth_year < 1900 or birth_year > current_year or
            days_sick < 0 or
            temp < 30 or temp > 45 or
            cost <= 0):
        print("Dữ liệu không hợp lệ")
        exit()

    # ===== 3. Tính toán =====
    age = current_year - birth_year
    surcharge = cost * 0.1
    total_cost = cost + surcharge

    # ===== 4. Phân loại tình trạng =====
    if temp > 38 and days_sick > 3:
        status = "Nguy hiểm"
    elif temp > 38:
        status = "Sốt cao"
    elif temp > 37.5:
        status = "Sốt nhẹ"
    else:
        status = "Bình thường"

    # ===== 5. Đánh giá ưu tiên (nested if) =====
    if status == "Nguy hiểm":
        if age > 60:
            priority = "Cấp cứu"
        else:
            priority = "Ưu tiên cao"
    else:
        priority = "Bình thường"

    # ===== 6. Mức chi phí (toán tử 3 ngôi) =====
    cost_level = "Cao" if total_cost > 500000 else "Thấp"

    # ===== 7. In kết quả =====
    print("\n--- KẾT QUẢ ---")
    print("Tên:", name)
    print("Tuổi:", age)
    print("Nhiệt độ:", temp, "°C")
    print("Số ngày bệnh:", days_sick)
    print()
    print("Tình trạng:", status)
    print("Mức độ ưu tiên:", priority)
    print()
    print("Tổng chi phí:", total_cost, "VND")
    print("Mức chi phí:", cost_level)

if __name__ == '__main__':
    print_hi('PyCharm')
