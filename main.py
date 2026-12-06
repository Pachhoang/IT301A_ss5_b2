"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, clean, normalize, is_valid, check_digit, invalid_codes, receive

DIGITS = "0123456789"


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()
    if choice == "1":
        code_text = input("Mã vận đơn: ")
        try:
            code = normalize(code_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        if is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")
    elif choice == "2":
        body = clean(input("9 chữ số đầu: "))
        # Cần đúng 9 ký tự và toàn chữ số 0-9.
        if len(body) != 9 or not all(char in DIGITS for char in body):
            print("Lỗi: Cần đúng 9 chữ số")
            return
        print(f"Mã đầy đủ: JT{body}{check_digit(body)}")
    else:
        print("Lựa chọn không hợp lệ.")


def receive_menu(parcels):
    """Chức năng 2: hỏi mã và người nhận; in kết quả hoặc "Lỗi: <thông báo>"."""
    code_text = input("Mã vận đơn: ")
    name = input("Người nhận: ")
    try:
        parcel = receive(parcels, code_text, name)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")


def batch_menu():
    """Chức năng 3: nhập các mã cách nhau bởi dấu phẩy; in số mã hợp lệ và các mã sai (giữ thứ tự)."""
    line = input("Các mã cách nhau bởi dấu phẩy: ")
    # Mục trống (ví dụ dấu phẩy thừa) không chứa mã nào nên bỏ qua; nhập trống cho lô rỗng.
    codes = [item.strip() for item in line.split(",") if item.strip() != ""]
    wrong = invalid_codes(codes)
    print(f"Hợp lệ {len(codes) - len(wrong)}/{len(codes)} mã.")
    # Lô không có mã sai thì không in dòng "Mã sai".
    if wrong:
        print("Mã sai: " + ", ".join(wrong))


def list_menu(parcels):
    """Chức năng 4: in các đơn đã nhận, mỗi đơn một dòng có số thứ tự."""
    if not parcels:
        print("Chưa có đơn nào.")
        return
    for number, (code, name) in enumerate(parcels, start=1):
        print(f"{number}. {code} | {name}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    actions = {"1": check_menu, "2": lambda: receive_menu(parcels), "3": batch_menu, "4": lambda: list_menu(parcels)}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Hết dữ liệu nhập: thoát êm thay vì báo lỗi.
            break
        if choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        if choice in actions:
            try:
                actions[choice]()
            except RecursionError:
                # Chuỗi hoặc lô nhập vào dài cỡ nghìn phần tử vượt giới hạn độ sâu đệ quy: báo lỗi, quay về menu.
                print("Lỗi: Dữ liệu nhập quá dài")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
