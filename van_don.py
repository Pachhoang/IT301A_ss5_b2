"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]

DIGITS = "0123456789"
FORMAT_ERROR = "Mã vận đơn phải gồm JT và 10 chữ số"


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    # Cơ sở: chuỗi rỗng thì làm sạch xong vẫn là chuỗi rỗng.
    if text == "":
        return ""
    # Bước đệ quy: làm sạch phần còn lại (chuỗi ngắn đi 1 ký tự, tiến về cơ sở).
    cleaned_rest = clean(text[1:])
    first = text[0]
    # Phần ghép: ký tự đầu là dấu cách hoặc gạch ngang thì bỏ; ngược lại đổi sang chữ hoa rồi ghép lên đầu.
    if first == " " or first == "-":
        return cleaned_rest
    return first.upper() + cleaned_rest


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    # Cơ sở: không còn chữ số nào thì tổng bằng 0.
    if digits == "":
        return 0
    value = DIGITS.index(digits[-1])
    # Gấp đôi ở vị trí được gấp; được số lớn hơn 9 thì trừ 9.
    if double:
        value = value * 2
        if value > 9:
            value = value - 9
    # Bước đệ quy: bỏ chữ số cuối và đảo trạng thái gấp đôi (chuỗi ngắn đi 1 ký tự).
    # Phần ghép: giá trị chữ số vừa xét cộng tổng của phần còn lại.
    return value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    # Chữ số kiểm tra sẽ đứng bên phải body, nên chữ số cuối của body nằm ở vị trí thứ 2: phải gấp đôi.
    total = luhn_sum(body, True)
    # Bù cho tổng chia hết cho 10; "% 10" ngoài cùng xử lý trường hợp tổng đã chia hết (cần 0, không phải 10).
    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    code = clean(text)
    if len(code) != 12 or not code.startswith("JT"):
        raise ValueError(FORMAT_ERROR)
    # Chỉ nhận chữ số 0-9 ở phần số.
    if not all(char in DIGITS for char in code[2:]):
        raise ValueError(FORMAT_ERROR)
    return code


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    # Chữ số cuối không gấp đôi (double=False); mã đúng khi tổng chia hết cho 10.
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    # Cơ sở: lô rỗng thì không có mã sai.
    if len(codes) == 0:
        return []
    # Bước đệ quy: tìm mã sai trong phần còn lại (lô ngắn đi 1 mã).
    rest_invalid = invalid_codes(codes[1:])
    shown = codes[0].strip()
    try:
        good = is_valid(normalize(shown))
    except ValueError:
        good = False
    # Phần ghép: mã đầu sai thì đứng đầu list kết quả, nên thứ tự ban đầu được giữ.
    if good:
        return rest_invalid
    return [shown] + rest_invalid


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if any(parcel[0] == code for parcel in parcels):
        raise ValueError(f"Mã {code} đã được nhận")
    name = name.strip()
    if name == "":
        raise ValueError("Người nhận không được để trống")
    # Kiểm tra xong mới ghi, nên lỗi không làm đổi danh sách.
    parcel = [code, name]
    parcels.append(parcel)
    return parcel
