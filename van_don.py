"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    if not text:
        return ""
    first_char = text[0]
    if first_char == " " or first_char == "-":
        return clean(text[1:])
    return first_char.upper() + clean(text[1:])


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    if not digits:
        return 0
    last_digit = int(digits[-1])
    if double:
        digit_value = last_digit * 2
        if digit_value > 9:
            digit_value -= 9
    else:
        digit_value = last_digit
    return digit_value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    cleaned_body = clean(body)
    if len(cleaned_body) != 9 or not cleaned_body.isascii() or not cleaned_body.isdigit():
        raise ValueError("Cần đúng 9 chữ số")
    # Khi ghép thêm chữ số kiểm tra ở cuối (double=False), chữ số thứ 9 của body ở vị trí thứ 2 từ phải sang (double=True)
    partial_sum = luhn_sum(cleaned_body, True)
    return (10 - (partial_sum % 10)) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    cleaned_code = clean(text)
    if (
        len(cleaned_code) != 12
        or not cleaned_code.startswith("JT")
        or not cleaned_code[2:].isascii()
        or not cleaned_code[2:].isdigit()
    ):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned_code


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    if not codes:
        return []
    raw_code = codes[0].strip()
    try:
        normalized_code = normalize(raw_code)
        code_ok = is_valid(normalized_code)
    except ValueError:
        code_ok = False

    rest_bad = invalid_codes(codes[1:])
    if code_ok:
        return rest_bad
    return [raw_code] + rest_bad


def _has_parcel_code(parcels, target_code):
    """Hàm phụ đệ quy kiểm tra mã vận đơn đã có trong danh sách đã nhận hay chưa."""
    if not parcels:
        return False
    if parcels[0][0] == target_code:
        return True
    return _has_parcel_code(parcels[1:], target_code)


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    normalized_code = normalize(code_text)
    if not is_valid(normalized_code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if _has_parcel_code(parcels, normalized_code):
        raise ValueError(f"Mã {normalized_code} đã được nhận")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Người nhận không được để trống")

    new_parcel = [normalized_code, clean_name]
    parcels.append(new_parcel)
    return new_parcel
