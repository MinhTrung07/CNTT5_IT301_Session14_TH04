"""Quét vé vào phòng chiếu Lotte Cinema: chặn vé quét hai lần, vé lạ, thống kê khách đã vào."""


def make_show():
    """Có sẵn. Vé của suất chiếu mẫu: mã vé -> ghế, theo thứ tự bán."""
    return {"LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
            "LT1005": "H10", "LT1006": "H11", "LT1007": "A01", "LT1008": "A02"}


def _clean_code(raw_text):
    """Chuẩn hóa mã vé: loại khoảng trắng hai đầu và chuyển chữ in hoa."""
    return raw_text.strip().upper()


def scan(tickets, scanned, code_text):
    """Quét một vé; trả ghế. scanned là set mã vé đã quét."""
    # Tra cứu trực tiếp trên dict tickets và set scanned đều đạt O(1) trung bình
    code = _clean_code(code_text)
    seat_no = tickets.get(code)
    if seat_no is None:
        raise ValueError("Vé không thuộc suất chiếu này: " + code)
    if code in scanned:
        raise ValueError("Vé %s đã quét, ghế %s" % (code, seat_no))
    scanned.add(code)
    return seat_no


def refund(tickets, scanned, code_text):
    """Hoàn vé chưa quét; trả ghế được trả lại."""
    code = _clean_code(code_text)
    seat_no = tickets.get(code)
    if seat_no is None:
        raise ValueError("Vé không thuộc suất chiếu này: " + code)
    if code in scanned:
        raise ValueError("Vé đã quét, không hoàn được")
    del tickets[code]
    return seat_no


def arrived_line(tickets, scanned):
    """Dòng "Đã vào k/n khách"."""
    return "Đã vào %d/%d khách" % (len(scanned), len(tickets))


def not_arrived(tickets, scanned):
    """List "mã (ghế)" của vé chưa quét, theo thứ tự bán."""
    # Duyệt dict tickets để giữ nguyên thứ tự bán và kiểm tra O(1) trên set scanned
    waiting = []
    for code, seat_no in tickets.items():
        if code not in scanned:
            waiting.append("%s (%s)" % (code, seat_no))
    return waiting
