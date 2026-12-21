# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Quét vé (`scan`) | `code_text: str` — mã vé (không phân biệt hoa/thường, bỏ khoảng trắng hai đầu) | `Mời vào, ghế <ghế>.` | - Vé suất khác hoặc vé đã hoàn: `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`<br>- Vé đã quét trước đó (kể cả nhập thường/hoa khác): `Lỗi: Vé <MÃ> đã quét, ghế <ghế>` (không đổi số khách đã vào) |
| 2. Hoàn vé (`refund`) | `code_text: str` — mã vé cần hoàn | `Đã hoàn vé, ghế <ghế> được mở bán lại.` (xóa vé khỏi `tickets`) | - Vé lạ hoặc đã hoàn rồi: `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`<br>- Vé đã quét vào phòng: `Lỗi: Vé đã quét, không hoàn được` (vé vẫn giữ trong `tickets` và `scanned`) |
| 3. Thống kê suất chiếu (`arrived_line`, `not_arrived`) | Menu phụ `sub_opt: str` (`"1"` hoặc `"2"`) | - Chọn `1`: `Đã vào k/n khách`<br>- Chọn `2`: `Chưa vào: <mã1 (ghế1), ...>` theo đúng thứ tự bán | - Tất cả vé đã vào: `Chưa vào: không có`<br>- Sau khi hoàn vé: mẫu số `n` giảm theo `len(tickets)`<br>- Chọn ngoài `1..2`: `Lựa chọn không hợp lệ.` |
| 4. Thoát | Lựa chọn `"4"` (hoặc nhập ngoài `1..4`) | `Đã vào k/n khách. Đóng cửa phòng chiếu!` | - Lựa chọn chính ngoài `1..4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `tickets = make_show()` (`dict` lưu `mã_vé -> ghế` theo thứ tự bán) và `scanned = set()` (tập mã vé đã qua cửa).
2. Vòng lặp chính:
   - In menu 4 lựa chọn bằng `show_menu()` và đọc lựa chọn `opt` (xử lý `EOFError` để thoát an toàn).
   - Nếu `opt == "4"`: gọi `arrived_line(tickets, scanned)` in tổng kết rồi dừng vòng lặp.
   - Nếu `opt` không nằm trong `{"1", "2", "3"}`: in thông báo sai lựa chọn và lặp lại.
   - Nếu `opt` hợp lệ: gọi hàm xử lý tương ứng (`_do_scan`, `_do_refund`, `_do_stats`) trong khối `try ... except ValueError as err`:
     - Mọi logic kiểm tra chuẩn hóa mã (`strip().upper()`), tra cứu và cập nhật trạng thái nằm hoàn toàn ở `quet_ve.py` (không dùng `input`/`print`).
     - Lỗi nghiệp vụ được bắt và in `"Lỗi: <thông báo>"`, chương trình tiếp tục nhận lệnh mới.

## 3. Sau từng thao tác

Theo dõi trạng thái trên kịch bản màn hình mẫu (bắt đầu từ 8 vé `LT1001..LT1008`, `scanned = set()`):

| Thao tác | scanned | Số vé của suất | Kết quả |
|---|---|---:|---|
| Khởi tạo `make_show()` | `{}` | 8 | Sẵn sàng soát 8 vé |
| 1. Quét `LT1001` | `{"LT1001"}` | 8 | `Mời vào, ghế F07.` |
| 2. Quét `lt1001` | `{"LT1001"}` | 8 | `Lỗi: Vé LT1001 đã quét, ghế F07` |
| 3. Quét `LT2001` | `{"LT1001"}` | 8 | `Lỗi: Vé không thuộc suất chiếu này: LT2001` |
| 4. Quét `lt1003` | `{"LT1001", "LT1003"}` | 8 | `Mời vào, ghế G01.` |
| 5. Hoàn vé `LT1005` | `{"LT1001", "LT1003"}` | 7 | `Đã hoàn vé, ghế H10 được mở bán lại.` (`LT1005` bị xóa khỏi `tickets`) |
| 6. Hoàn vé `LT1003` | `{"LT1001", "LT1003"}` | 7 | `Lỗi: Vé đã quét, không hoàn được` |
| 7. Thống kê `1` | `{"LT1001", "LT1003"}` | 7 | `Đã vào 2/7 khách` |
| 8. Thống kê `2` | `{"LT1001", "LT1003"}` | 7 | `Chưa vào: LT1002 (F08), LT1004 (G02), LT1006 (H11), LT1007 (A01), LT1008 (A02)` |
| 9. Quét lại `LT1005` | `{"LT1001", "LT1003"}` | 7 | `Lỗi: Vé không thuộc suất chiếu này: LT1005` |

## 4. Dict, set và Big-O

- **Vì sao `tickets` dùng `dict`:** Mỗi mã vé cần gắn với đúng một giá trị phụ là **số ghế** (`mã_vé -> ghế`), cần tra ghế nhanh O(1) khi soát/hoàn vé, xóa nhanh O(1) khi hoàn vé, đồng thời `dict` Python (3.7+) **giữ nguyên thứ tự bán** để liệt kê vé chưa vào đúng thứ tự.
- **Vì sao `scanned` dùng `set`:** Với vé đã qua cổng chỉ cần biết câu hỏi có/không (`code in scanned`) chứ không cần gắn thêm giá trị và không cần thứ tự. `set` dùng bảng băm nên kiểm tra trùng và thêm phần tử đều mất **O(1)** trung bình, gọn bộ nhớ hơn `dict`.
- **Độ phức tạp Big-O** (gọi `n = len(tickets)`):
  - **`scan(tickets, scanned, code_text)`:** Thời gian **O(1)** trung bình (`tickets.get`, `code in scanned`, `scanned.add` đều O(1)); bộ nhớ phụ **O(1)**. Nhờ đó quét 50.000 vé trên suất 100.000 vé hoàn tất trong chưa đầy 0,1 giây.
  - **`refund(tickets, scanned, code_text)`:** Thời gian **O(1)** trung bình (`tickets.get`, `code in scanned`, `del tickets[code]`); bộ nhớ phụ **O(1)**.
  - **`not_arrived(tickets, scanned)`:** Thời gian **O(n)** trung bình — duyệt 1 lượt qua `n` cặp trong `tickets`, mỗi bước kiểm tra `code not in scanned` tốn O(1); bộ nhớ phụ **O(n)** trong trường hợp tệ nhất (khi chưa ai vào).
