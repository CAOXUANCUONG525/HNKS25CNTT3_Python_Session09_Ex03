order_list = ["GE001", "GE002", "GE003"]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    user_choice = input("Vui lòng chọn chức năng (1-4): ").strip()
    match user_choice:
        case "1":
            if  order_list:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, order_code in enumerate(order_list, start=1):
                    print(f"{index}. {order_code}")
        case "2":
            new_oder = input("nhập đơn hàng mới :").strip().upper()
            order_list.append(new_oder)
        case "3":
            cancel_order = input("nhập mã đơn hàng cần xóa").strip().upper()
            if cancel_order in order_list:
                order_list.remove(cancel_order)
                print(f"Đã xóa thành công đơn hàng: {cancel_order}")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")
        case "4":
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

# (1) Phân tích và thiết kế giải phápPhân tích Input / OutputDữ liệu đầu vào (Input):
# Lựa chọn menu: Kiểu chuỗi (str) từ người dùng nhập vào bàn phím.Mã đơn hàng mới / 
# Mã cần xóa: Kiểu chuỗi (str), có thể chứa khoảng trắng thừa hoặc viết thường (ví dụ: "  ge004  ").
# Dữ liệu đầu ra (Output):Giao diện menu và các thông báo trạng thái in ra màn hình (Console).
# Danh sách đơn hàng được cập nhật liên tục trong bộ nhớ.Đề xuất giải phápLưu trữ dữ liệu: 
# Sử dụng một danh sách (list) chứa các chuỗi ký tự (str) đại diện cho mã đơn hàng.
# Vòng lặp chính: Dùng vòng lặp vô hạn while True để duy trì chương trình chạy liên tục cho đến khi người dùng chọn thoát (chức năng 4).
# Chuẩn hóa dữ liệu đầu vào:Sử dụng phương thức .strip() để loại bỏ toàn bộ khoảng trắng ở hai đầu chuỗi.
# Sử dụng phương thức .upper() để chuyển toàn bộ ký tự thành chữ hoa, giải quyết triệt để Bẫy 1.
# Kiểm tra tính hợp lệ (Validation):Sử dụng từ khóa in để kiểm tra sự tồn tại của mã đơn hàng trong danh sách trước khi xóa,
#  giải quyết Bẫy 2.Sử dụng cấu trúc điều kiện if-elif-else để phân loại và xử lý các lựa chọn menu, 
# giải quyết Bẫy 3.Thiết kế thuật toán (Luồng chương trình)Khởi tạo danh sách
#  order_list = ["GE001", "GE002", "GE003"].Bắt đầu vòng lặp while True:Hiển thị bảng Menu 4 chức năng.
# Nhận đầu vào user_choice = input().Nếu user_choice == "1":Nếu danh sách rỗng, in ra thông báo trống.
# Ngược lại, duyệt qua danh sách bằng hàm enumerate() để in ra số thứ tự kèm mã đơn.Nếu user_choice == "2":
# Yêu cầu nhập mã đơn mới.Chuẩn hóa mã đơn (xóa khoảng trắng, chuyển chữ hoa).Dùng .append() để thêm vào cuối danh sách.
# Nếu user_choice == "3":Yêu cầu nhập mã đơn cần xóa.Chuẩn hóa mã đơn nhập vào.Nếu mã đơn tồn tại trong danh sách, dùng .remove() để xóa.
# Ngược lại, in thông báo lỗi không tìm thấy.Nếu user_choice == "4":In thông báo "Thoát chương trình." và gọi lệnh break để dừng vòng lặp.
# Trường hợp khác (Else):In thông báo "Lựa chọn không hợp lệ, vui lòng nhập lại!".
