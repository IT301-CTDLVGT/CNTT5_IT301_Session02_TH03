"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số.
    Sai báo ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")."""
    code = text.strip().upper()
    is_valid_prefix = len(code) == 5 and code[:2].isascii() and code[:2].isalpha()
    is_valid_suffix = len(code) == 5 and code[2:].isascii() and code[2:].isdigit()
    if not (is_valid_prefix and is_valid_suffix):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError("Số hành khách phải là số nguyên dương")."""
    cleaned = text.strip()
    try:
        count = int(cleaned)
    except ValueError:
        raise ValueError("Số hành khách phải là số nguyên dương") from None
    if count <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return count


def first_k(passengers, k):
    """List k hành khách đầu (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k <= 0:
        return []
    return passengers[:k]


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k <= 0:
        return []
    return passengers[-k:]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối. Trả về (hành khách hoặc None, số lần so sánh mã)."""
    target_code = code.strip().upper()
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == target_code:
            return passenger, comparisons
    return None, comparisons


def find_early_stop(passengers, code):
    """Tìm từ đầu, dựa vào danh sách đã xếp: gặp mã lớn hơn code thì dừng ngay vì phía sau không thể có.
    Trả về (hành khách hoặc None, số lần so sánh mã; mỗi phần tử xét là một lần)."""
    target_code = code.strip().upper()
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        current_code = passenger[0]
        if current_code == target_code:
            return passenger, comparisons
        # Danh sách đã xếp tăng dần nên gặp mã lớn hơn là dừng ngay
        if current_code > target_code:
            return None, comparisons
    return None, comparisons


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã; trả về vị trí (đếm từ 1).
    Lỗi (danh sách giữ nguyên): thông báo của normalize_code, "Mã đặt chỗ <MÃ> đã check-in",
    "Họ tên không được để trống", "Hành lý phải là số nguyên từ 0 đến 40 kg"."""
    code = normalize_code(code_text)

    # Tìm vị trí chèn phù hợp đồng thời kiểm tra trùng mã
    insert_index = len(passengers)
    for index, passenger in enumerate(passengers):
        if passenger[0] == code:
            raise ValueError(f"Mã đặt chỗ {code} đã check-in")
        if passenger[0] > code and insert_index == len(passengers):
            insert_index = index

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Họ tên không được để trống")

    try:
        baggage_kg = int(kg_text.strip())
    except ValueError:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg") from None
    if baggage_kg < 0 or baggage_kg > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    # Chỉ chèn sau khi mọi dữ liệu đều hợp lệ để không làm biến đổi danh sách khi gặp lỗi
    passengers.insert(insert_index, [code, clean_name, baggage_kg])
    return insert_index + 1


def baggage_stats(passengers):
    """Trả về (tổng kg hành lý, số hành khách có hành lý vượt BAGGAGE_LIMIT kg). Bộ nhớ phụ O(1): không tạo list phụ."""
    total_kg = 0
    over_limit_count = 0
    for passenger in passengers:
        baggage_kg = passenger[2]
        total_kg += baggage_kg
        if baggage_kg > BAGGAGE_LIMIT:
            over_limit_count += 1
    return total_kg, over_limit_count
