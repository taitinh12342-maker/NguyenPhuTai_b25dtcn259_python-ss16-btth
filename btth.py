blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

inventory = []

# Chuyển dữ liệu ban đầu về dạng list dễ xử lý
for value in blood_inventory:
    data = value.split("-")

    if "" in data:
        index_empty = data.index("")
        data[index_empty - 1] += "-"
        data.pop(index_empty)

    inventory.append(data)


def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("--------------------------------------------------------------")

    for bag in inventory:
        print(
            f"{bag[0]:<7} | "
            f"{bag[1]:<15} | "
            f"{bag[2]:<8} | "
            f"{bag[3]:<8} | "
            f"{bag[4]}"
        )


def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    ma_tui = input("Mã túi máu: ")
    nguoi_hien = input("Tên người hiến: ")
    nhom_mau = input("Nhóm máu: ")
    the_tich = input("Thể tích (ml): ")
    ngay_het_han = input("Ngày hết hạn: ")

    inventory.append([
        ma_tui,
        nguoi_hien,
        nhom_mau,
        the_tich,
        ngay_het_han
    ])

    print("Thêm túi máu thành công!")


def update_expiry(inventory):
    print("\n--- CẬP NHẬT NGÀY HẾT HẠN ---")

    ma_tui = input("Nhập mã túi máu cần sửa: ")

    for bag in inventory:
        if bag[0] == ma_tui:
            ngay_moi = input("Nhập ngày hết hạn mới: ")
            bag[4] = ngay_moi
            print("Cập nhật thành công!")
            return

    print("Không tìm thấy mã túi máu!")


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    ma_tui = input("Nhập mã túi máu cần xóa: ")

    for bag in inventory:
        if bag[0] == ma_tui:
            inventory.remove(bag)
            print("Đã xóa túi máu!")
            return

    print("Không tìm thấy mã túi máu!")


while True:
    print("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
========================================
""")

    try:
        choice = int(input("Chọn chức năng (1-5): "))
    except ValueError:
        print("Vui lòng nhập số!")
        continue

    match choice:
        case 1:
            display_inventory(inventory)

        case 2:
            add_blood_bag(inventory)

        case 3:
            update_expiry(inventory)

        case 4:
            remove_blood_bag(inventory)

        case 5:
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")