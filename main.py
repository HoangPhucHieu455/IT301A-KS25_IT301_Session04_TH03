"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, clean, normalize, is_valid, check_digit, invalid_codes, receive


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
    sub_choice = input("Chọn: ").strip()

    if sub_choice == "1":
        code_input = input("Mã vận đơn: ")
        try:
            normalized_code = normalize(code_input)
            if is_valid(normalized_code):
                print(f"Mã {normalized_code} hợp lệ.")
            else:
                print(f"Mã {normalized_code} sai chữ số kiểm tra.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif sub_choice == "2":
        body_input = input("9 chữ số đầu: ")
        try:
            cleaned_body = clean(body_input)
            last_digit = check_digit(body_input)
            print(f"Mã đầy đủ: JT{cleaned_body}{last_digit}")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        print("Lựa chọn không hợp lệ.")


def print_parcels_recursive(parcels, index=1):
    """In danh sách đơn đã nhận kèm số thứ tự bằng đệ quy."""
    if not parcels:
        return
    parcel = parcels[0]
    print(f"{index}. {parcel[0]} | {parcel[1]}")
    print_parcels_recursive(parcels[1:], index + 1)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            check_menu()
        elif choice == "2":
            code_input = input("Mã vận đơn: ")
            name_input = input("Người nhận: ")
            try:
                added_parcel = receive(parcels, code_input, name_input)
                print(f"Đã nhận {added_parcel[0]} cho {added_parcel[1]}. Có {len(parcels)} đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            batch_input = input("Nhập lô mã (cách nhau bởi dấu phẩy): ")
            if not batch_input.strip():
                print("Hợp lệ 0/0 mã.")
            else:
                raw_codes = batch_input.split(",")
                bad_list = invalid_codes(raw_codes)
                valid_count = len(raw_codes) - len(bad_list)
                print(f"Hợp lệ {valid_count}/{len(raw_codes)} mã.")
                if bad_list:
                    print("Mã sai: " + ", ".join(bad_list))
        elif choice == "4":
            if not parcels:
                print("Chưa nhận đơn nào.")
            else:
                print_parcels_recursive(parcels)
        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
