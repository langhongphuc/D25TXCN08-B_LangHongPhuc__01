students = [
    {
        "id": "SV001",
        "ten": "Nguyen Van A",
        "diem_toan": 8.5,
        "diem_ly": 7.0,
        "diem_hoa": 9.0,
        "diem_tb": 8.17,
        "xep_loai": "Gioi"
    }
]

choice = ""

while choice != "10":
    print("""
========= MENU =========
1. Hiển thị danh sách sinh viên
2. Thêm mới sinh viên
3. Cập nhật sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Sắp xếp danh sách sinh viên
7. Thống kê điểm TB
8. Sinh viên điểm cao nhất / thấp nhất
9. Phân loại học lực
10. Thoát
========================
""")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if students == []:
            print("Danh sách rỗng!")

        else:
            print("\n===== DANH SACH SINH VIEN =====")
            print(
                f"{'ID':<10}"
                f"{'Ten':<25}"
                f"{'Toan':<10}"
                f"{'Ly':<10}"
                f"{'Hoa':<10}"
                f"{'TB':<10}"
                f"{'Xep Loai':<15}"
            )

            for sv in students:
                print(
                    f"{sv['id']:<10}"
                    f"{sv['ten']:<25}"
                    f"{sv['diem_toan']:<10}"
                    f"{sv['diem_ly']:<10}"
                    f"{sv['diem_hoa']:<10}"
                    f"{sv['diem_tb']:<10}"
                    f"{sv['xep_loai']:<15}"
                )

    elif choice == "2":
        print("\n===== THÊM SINH VIÊN =====")

        student_id = input("Nhập mã SV: ")

        check = False

        for sv in students:
            if sv["id"] == student_id:
                check = True

        if check == True:
            print("Mã sinh viên đã tồn tại!")

        else:
            name = input("Nhập tên sinh viên: ")

            math = float(input("Nhập điểm Toán: "))
            while math < 0 or math > 10:
                math = float(input("Nhập lại điểm Toán: "))

            physic = float(input("Nhập điểm Lý: "))
            while physic < 0 or physic > 10:
                physic = float(input("Nhập lại điểm Lý: "))

            chemis = float(input("Nhập điểm Hóa: "))
            while chemis < 0 or chemis > 10:
                chemis = float(input("Nhập lại diểm Hóa: "))

            average = round((math + physic + chemis) / 3, 2)

            if average < 5:
                rating = "Yếu"

            elif average < 7:
                rating = "Trung Bình"

            elif average < 8:
                rating = "Khá"

            else:
                rating = "Giỏi"

            student = {
                "id": student_id,
                "ten": name,
                "diem_toan": math,
                "diem_ly": physic,
                "diem_hoa": chemis,
                "diem_tb": average,
                "xep_loai": rating
            }

            students.append(student)
            print("Thêm sinh viên thành công!")

    elif choice == "3":
        student_id = input("Nhập mã SV cần sửa: ")

        found = False

        for sv in students:
            if sv["id"] == student_id:

                found = True

                sv["math"] = float(input("Nhập điểm Toán mới: "))
                sv["physic"] = float(input("Nhập điểm Lý mới: "))
                sv["chemis"] = float(input("Nhập điểm Hóa mới: "))
                sv["average"] = round((sv["math"] + sv["physic"] + sv["chemis"]) / 3, 2)
                    
                if sv["average"] < 5:
                    sv["rating"] = "Yếu"

                elif sv["average"] < 7:
                    sv["rating"] = "Trung Bình"

                elif sv["average"] < 8:
                    sv["rating"] = "Khá"

                else:
                    sv["rating"] = "Giỏi"

                print("Cập nhật thành công!")

        if found == False:
            print("Không tìm thấy sinh viên!")

    elif choice == "4":
        student_id = input("Nhập mã SV cần xóa: ")

        found = False

        for sv in students:
            if sv["id"] == student_id:

                found = True

                confirm = input("Bạn có chắc muốn xóa? (y/n): ")

                if confirm == "y":
                    students.remove(sv)
                    print("Đã xóa sinh viên!")

                else:
                    print("Đã hủy xóa!")

        if found == False:
            print("Không tìm thấy sinh viên!")

    elif choice == "5":
        keyword = input("Nhập tên hoặc mã SV cần tìm: ")
            
        found = False

        for sv in students:
            if (keyword.lower() in sv["ten"].lower() or keyword == sv["id"]):

                found = True

                print("\n----------------")
                print("ID:", sv["id"])
                print("Tên:", sv["ten"])
                print("Điểm TB:", sv["diem_tb"])
                print("Xếp loại:", sv["xep_loai"])

        if found == False:
            print("Không tìm thấy sinh viên!")

    elif choice == "6":

        print("""
1. Sắp xếp theo điểm TB giảm dần
2. Sắp xếp theo tên A-Z
""")

        choose = input("Nhập lựa chọn: ")

        if choose == "1":
            students.sort(key=lambda sv: sv["diem_tb"], reverse = True)
            print("Đã sắp xếp theo điểm TB!")

        elif choose == "2":
            students.sort(key=lambda sv: sv["ten"])
            print("Đã sắp xếp theo tên!")

        else:
            print("Lựa chọn không hợp lệ!")

    elif choice == "7":

        gioi = 0
        kha = 0
        tb = 0
        yeu = 0

        for sv in students:

            if sv["xep_loai"] == "Giỏi":
                gioi += 1

            elif sv["xep_loai"] == "Khá":
                kha += 1

            elif sv["xep_loai"] == "Trung Bình":
                tb += 1

            else:
                yeu += 1

        print("\n===== THONG KE =====")
        print("Giỏi:", gioi)
        print("Khá:", kha)
        print("Trung Bình:", tb)
        print("Yếu:", yeu)

    elif choice == "8":
        if students == []:
            print("Danh sách rỗng!")

        else:
            max_sv = students[0]
            min_sv = students[0]

            for sv in students:
                if sv["diem_tb"] > max_sv["diem_tb"]:
                    max_sv = sv

                if sv["diem_tb"] < min_sv["diem_tb"]:
                    min_sv = sv

            print("\n===== SINH VIÊN CAO NHẤT =====")
            print(max_sv["ten"], "-", max_sv["diem_tb"])

            print("\n===== SINH VIÊN THẤP NHẤT =====")
            print(min_sv["ten"], "-", min_sv["diem_tb"])

    elif choice == "9":
        print("""
< 5.0           : Yếu
[5.0 - 7.0)     : Trung Bình
[7.0 - 8.0)     : Khá
[8.0 - 10.0]    : Giỏi
""")

    elif choice == "10":

        print("Tạm biệt!")

    else:
        print("Lựa chọn không hợp lệ!")