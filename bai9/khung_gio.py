"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    if not isinstance(text, str):
        return None

    cleaned = text.strip()
    # Chuỗi hợp lệ phải có đúng 5 ký tự dạng "HH:MM"
    if len(cleaned) != 5 or cleaned[2] != ":":
        return None

    hh_part = cleaned[:2]
    mm_part = cleaned[3:]

    # Kiểm tra cả giờ và phút đều là 2 chữ số ASCII '0'..'9' trước khi ép kiểu int
    if not (
        "0" <= hh_part[0] <= "9"
        and "0" <= hh_part[1] <= "9"
        and "0" <= mm_part[0] <= "9"
        and "0" <= mm_part[1] <= "9"
    ):
        return None

    hour = int(hh_part)
    minute = int(mm_part)

    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ) (xem đề, mục 2.2)."""
    # Dùng mảng cố định 24 ô đếm (bộ nhớ phụ O(1)), duyệt danh sách đúng 1 lần (thời gian O(n))
    counts = [0] * 24
    invalid_count = 0

    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid_count = count_by_hour(times)

    max_orders = 0
    best_hour = 0

    # Duyệt từ 0 đến 23 và chỉ cập nhật khi lớn hơn hẳn (>) để giữ khung giờ sớm hơn khi bằng nhau
    for hour in range(24):
        if counts[hour] > max_orders:
            max_orders = counts[hour]
            best_hour = hour

    if max_orders == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    return (
        f"Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 "
        f"({max_orders} đơn). Bỏ qua {invalid_count} dòng lỗi."
    )


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))