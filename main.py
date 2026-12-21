"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def _do_scan(tickets, scanned):
    raw_code = input("Mã vé: ")
    seat_no = scan(tickets, scanned, raw_code)
    print("Mời vào, ghế %s." % seat_no)


def _do_refund(tickets, scanned):
    raw_code = input("Mã vé hoàn: ")
    released_seat = refund(tickets, scanned, raw_code)
    print("Đã hoàn vé, ghế %s được mở bán lại." % released_seat)


def _do_stats(tickets, scanned):
    print("1. Số khách đã vào")
    print("2. Vé chưa vào phòng chiếu")
    sub_opt = input("Chọn mục (1-2): ").strip()
    if sub_opt == "1":
        print(arrived_line(tickets, scanned))
    elif sub_opt == "2":
        missing = not_arrived(tickets, scanned)
        summary = ", ".join(missing) if missing else "không có"
        print("Chưa vào: " + summary)
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tickets = make_show()
    scanned = set()
    handlers = {
        "1": _do_scan,
        "2": _do_refund,
        "3": _do_stats,
    }

    while True:
        show_menu()
        try:
            opt = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break

        if opt == "4":
            print("%s. Đóng cửa phòng chiếu!" % arrived_line(tickets, scanned))
            break

        action = handlers.get(opt)
        if action is None:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
            continue

        try:
            action(tickets, scanned)
        except ValueError as err:
            print("Lỗi: %s" % err)


if __name__ == "__main__":
    main()
