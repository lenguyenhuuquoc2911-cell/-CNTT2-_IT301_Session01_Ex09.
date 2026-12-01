# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `text`: chuỗi thời điểm (`str`) | Số nguyên `int` từ `0` đến `23` (ví dụ `"20:15"` → `20`) | **Bẫy 1** (`" 09:05 "`): xóa khoảng trắng hai đầu, trả về `9`.<br>**Bẫy 2** (`"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""`): trả về `None`, không gây lỗi chương trình. |
| `count_by_hour(times)` | `times`: danh sách các chuỗi thời điểm (`list[str]`) | Bộ `(counts, invalid_count)` gồm `list` đúng 24 số nguyên (`counts[h]` là số đơn giờ `h`) và số dòng lỗi (`int`) | **Bẫy 1**: vẫn đếm vào ô giờ tương ứng.<br>**Bẫy 2**: không cộng vào `counts`, tăng `invalid_count` lên 1.<br>**Bẫy 5** (`[]` hoặc toàn dòng lỗi): trả về `([0]*24, len(times))`. |
| `peak_hour_message(times)` | `times`: danh sách các chuỗi thời điểm (`list[str]`) | Chuỗi thông báo (`str`): `"Giờ cao điểm: HH:00 - HH:59 (X đơn). Bỏ qua Y dòng lỗi."` | **Bẫy 3** (hai giờ bằng nhau): chọn giờ sớm hơn.<br>**Bẫy 4** (giờ 1 chữ số): định dạng 2 chữ số (`00`, `08`).<br>**Bẫy 5** (không có đơn hợp lệ): `"Chưa có đơn hàng hợp lệ. Bỏ qua Y dòng lỗi."` |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

- **Vì sao 24 ô đếm là đủ:** Một ngày chỉ có đúng 24 khung giờ nguyên cố định từ `0` đến `23`, và bài toán chỉ yêu cầu thống kê **tổng số lượng đơn** trong từng khung giờ để tìm giờ cao điểm chứ không cần truy xuất chi tiết từng đơn. Do đó, ta chỉ cần dùng một mảng `counts` gồm 24 biến đếm (tương ứng chỉ số `0..23`) để cộng dồn tần suất trong một lần duyệt duy nhất, không cần lưu lại toàn bộ danh sách đơn hàng.
- **Các ô khác 0 sau kịch bản chạy thử** (`times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]`, bỏ qua 3 dòng lỗi `"24:10"`, `"07:60"`, `"9:05"`):

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

## 3. Các bước kiểm tra trong parse_hour

Các bước kiểm tra thực hiện tuần tự như sau:
1. Kiểm tra kiểu dữ liệu: nếu `text` không phải kiểu `str` thì trả về `None`.
2. Cắt khoảng trắng hai đầu: `cleaned = text.strip()`.
3. Kiểm tra độ dài: nếu `len(cleaned) != 5` thì trả về `None` (loại bỏ chuỗi rỗng `""`, chuỗi thiếu số 0 ở đầu như `"9:05"`, hoặc chuỗi thừa ký tự).
4. Kiểm tra dấu phân cách: nếu `cleaned[2] != ":"` thì trả về `None`.
5. Kiểm tra ký tự số ASCII: tách `hh = cleaned[:2]` và `mm = cleaned[3:]`; nếu `hh` hoặc `mm` chứa ký tự không nằm trong `'0'..'9'` (ví dụ `"ab:cd"`, `"+9:05"`, `" 9:05"`) thì trả về `None`.
6. Chuyển đổi sang số nguyên và kiểm tra miền giá trị: `hour = int(hh)`, `minute = int(mm)`. Nếu `0 <= hour <= 23` và `0 <= minute <= 59` thì trả về `hour`; ngược lại (ví dụ `"24:10"`, `"07:60"`) trả về `None`.

**Vì sao phải kiểm tra độ dài và dấu `:` trước khi gọi `int()`:**
- Nếu gọi `int()` trực tiếp trên chuỗi sai định dạng (như `"ab:cd"`, `""` hoặc chuỗi thiếu dấu `:`), Python sẽ ném ngoại lệ `ValueError` làm dừng chương trình.
- Việc kiểm tra `len(cleaned) == 5` và `cleaned[2] == ":"` kết hợp kiểm tra từng ký tự `'0'..'9'` giúp loại bỏ ngay định dạng sai (như `"9:05"` hay `"-1:00"` hay `" 9:05"`) mà không cần dùng khối `try/except`, đồng thời bảo đảm `int(hh)` và `int(mm)` luôn thực thi an toàn.

## 4. Mã giả của peak_hour_message

```text
HÀM peak_hour_message(times):
    counts, invalid_count ← count_by_hour(times)

    max_orders ← 0
    best_hour ← 0

    // Duyệt tuần tự từ giờ 0 đến giờ 23
    FOR h FROM 0 TO 23:
        // Chỉ cập nhật khi số đơn LỚN HƠN HẲN (>) max_orders
        IF counts[h] > max_orders:
            max_orders ← counts[h]
            best_hour ← h

    IF max_orders == 0:
        RETURN "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."

    hh_str ← định_dạng_2_chữ_số(best_hour)
    RETURN "Giờ cao điểm: " + hh_str + ":00 - " + hh_str + ":59 (" + max_orders + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."