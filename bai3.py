# Danh sách đơn hàng ban đầu
order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    # --- Chức năng 1 ---
    if choice == "1":
        if not order_list:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for i, order in enumerate(order_list, start=1):
                print(f"{i}. {order}")

    # --- Chức năng 2 ---
    elif choice == "2":
        new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
        if new_order:
            order_list.append(new_order)
            print("Đã thêm đơn hàng:", new_order)
        else:
            print("Mã đơn hàng không hợp lệ!")

    # --- Chức năng 3 ---
    elif choice == "3":
        delete_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
        if delete_order in order_list:
            order_list.remove(delete_order)
            print("Đã xóa đơn hàng:", delete_order)
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")

    # --- Chức năng 4 ---
    elif choice == "4":
        print("Thoát chương trình.")
        break

    # --- Sai lựa chọn ---
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")