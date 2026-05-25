"""  
Phân tích các bước xử lý
Bước 1: Khởi tạo biến raw_data chứa toàn bộ dữ liệu nhân sự.
Bước 2:Hiển thị menu và dùng while True để chương trình chạy liên tục.
Bước 3:Kiểm tra lựa chọn menu:
+ Dùng isdigit() để kiểm tra hợp lệ.
+ Nếu sai thì báo lỗi và nhập lại.
Bước 4:Tách danh sách nhân viên bằng split("|").
Bước 5:Tách từng trường dữ liệu bằng split(";").
Bước 6:Chuẩn hóa dữ liệu:
+ ID → upper()
+ Họ tên → title()
+ Phòng ban → upper()
Bước 7:Xử lý số điện thoại:
+ Xóa dấu -
+ Kiểm tra bằng isdigit()
+ Hợp lệ → che 6 số đầu
+ Không hợp lệ → "Invalid Format"
Bước 8:In báo cáo bằng f-string căn lề.
Bước 9:Tìm kiếm nhân viên:
+Chuẩn hóa mã tìm kiếm bằng strip() và upper()
+So sánh với ID trong dữ liệu.
Bước 10:Nếu chọn 4 thì dùng break để thoát chương trình.
"""
# code hoàn chỉnh
raw_data = (
    " eMP-001; nguyen van a ;0987654321;sale | "
    "Emp-002; Tran Thi B; 0912-345-678 ; mkt | "
    "EMP-003 ; le van C ; 0988abc123 ; IT "
)

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 4:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:
        print("\nDữ liệu gốc:")
        print(raw_data)

    elif choice == 2:

        employees = raw_data.split("|")

        print(f"\n{'ID':<12}{'HỌ TÊN':<22}{'SỐ ĐIỆN THOẠI':<20}{'PHÒNG BAN':<10}")
        print("-" * 65)

        for employee in employees:

            parts = employee.split(";")

            emp_id = parts[0].strip().upper()
            full_name = parts[1].strip().title()

            phone = parts[2].strip()
            phone = phone.replace("-", "")

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"

            department = parts[3].strip().upper()

            print(f"{emp_id:<12}{full_name:<22}{phone:<20}{department:<10}")

    elif choice == 3:

        search_id = input("Nhập mã nhân viên cần tìm: ")

        search_id = search_id.strip().upper()

        employees = raw_data.split("|")

        found = False

        for employee in employees:

            parts = employee.split(";")

            emp_id = parts[0].strip().upper()
            full_name = parts[1].strip().title()

            phone = parts[2].strip()
            phone = phone.replace("-", "")

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"

            department = parts[3].strip().upper()

            if emp_id == search_id:

                print("\nTìm thấy nhân viên:")
                print(f"ID: {emp_id}")
                print(f"Tên: {full_name}")
                print(f"SĐT: {phone}")
                print(f"Phòng ban: {department}")

                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên")

    elif choice == 4:
        print("Thoát chương trình")
        break