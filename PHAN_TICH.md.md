# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
|---|---|---|---|
| discounted_price(price, percent) | price: giá gốc (int); percent: phần trăm giảm (int, từ 1 đến 90) | Giá sau giảm (int), đã làm tròn xuống đến nghìn đồng và không thấp hơn 1000 | percent ngoài 1..90 (0, 91, 95, -5) báo lỗi ValueError; số lẻ hàng trăm làm tròn xuống (84150 thành 84000); nếu giảm xuống dưới 1000 thì nâng lên 1000. |
| apply_discount_in_place(prices, percent) | prices: list giá gốc (list[int]); percent: phần trăm giảm (int, 1..90) | None (ghi đè giá mới trực tiếp vào list prices) | percent sai báo lỗi ValueError, list prices không bị sửa; list rỗng [] thì không làm gì và trả về None. |
| discounted_copy(prices, percent) | prices: list giá gốc (list[int]); percent: phần trăm giảm (int, 1..90) | List mới (list[int]) chứa giá sau giảm theo đúng thứ tự cũ | percent sai báo lỗi ValueError; list prices gốc giữ nguyên không bị đổi; list rỗng [] trả về list rỗng mới []. |
| total_after_discount(prices, percent) | prices: list giá gốc (list[int]); percent: phần trăm giảm (int, 1..90) | Tổng giá sau giảm của các sản phẩm (int) | percent sai báo lỗi ValueError; list rỗng [] trả về 0. |

## 2. Công thức làm tròn xuống đến nghìn đồng

Công thức chỉ dùng phép tính số nguyên:
max(1000, ((price * (100 - percent)) // 100 // 1000) * 1000)

| Giá gốc | Giảm 15% | Sau làm tròn |
|---|---|---|
| 259.000 | 220.150 | 220.000 |
| 99.000 | 84.150 | 84.000 |
| 1.500 | 1.275 | 1.000 |

## 3. Hình các list trong bộ nhớ sau mỗi hàm

Giả sử ban đầu prices = [259000, 99000, 1490000, 1500] và percent = 15:

- Sau apply_discount_in_place(prices, 15) (mục 2.2): chỉ có 1 list trong bộ nhớ, biến prices trỏ vào chính list đó sau khi bị sửa giá tại chỗ, hàm trả về None.
```text
prices ───> [220000, 84000, 1266000, 1000]  (1 list duy nhất, sửa trực tiếp)
```

- Sau preview = discounted_copy(prices, 15) (mục 2.3): có 2 list riêng biệt trong bộ nhớ, prices trỏ vào list giá gốc cũ, preview trỏ vào list mới.
```text
prices  ──> [259000, 99000, 1490000, 1500]  (list cũ giữ nguyên)
preview ──> [220000, 84000, 1266000, 1000]  (list mới tạo ra)
```

- Sau total = total_after_discount(prices, 15) (mục 2.4): chỉ có 1 list là prices ban đầu, total là số nguyên nên không tạo thêm list nào.
```text
prices ───> [259000, 99000, 1490000, 1500]  (1 list duy nhất, giữ nguyên)
total  ───> 1571000                         (biến số nguyên int)
```

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| discounted_price | O(1) | O(1) |
| apply_discount_in_place | O(n) | O(1) |
| discounted_copy | O(n) | O(n) |
| total_after_discount | O(n) | O(1) |

- Với gian hàng 200.000 sản phẩm, chỉ có hàm discounted_copy tạo thêm một list mới gồm 200.000 phần tử.
- Vì sao màn hình "Áp dụng" không dùng discounted_copy rồi gán đè: Vì discounted_copy tạo thêm một bản sao 200.000 phần tử làm tốn gấp đôi RAM trong khi màn hình "Áp dụng" không cần giữ giá cũ. Ngoài ra, nếu viết phép gán prices = discounted_copy(...) bên trong hàm thì biến prices ở bên ngoài vẫn trỏ tới list cũ chứ không cập nhật được.

## 5. Số lần kiểm tra percent; list có bị giảm giá dở dang không

- Với gian hàng 200.000 sản phẩm, discounted_copy gọi discounted_price 200.000 lần nên lệnh kiểm tra percent ở đầu discounted_price cũng chạy 200.000 lần.
- Phép kiểm tra này không làm đổi Big-O vì mỗi lần kiểm tra chỉ tốn O(1), lặp lại n lần vẫn là O(n).
- Nếu percent sai, hàm apply_discount_in_place không làm list bị giảm giá dở dang. Vì ở ngay lượt đầu tiên (i = 0), Python phải tính xong vế phải discounted_price(prices[0], percent) trước rồi mới gán vào prices[0]. Do discounted_price kiểm tra percent ngay dòng đầu nên sẽ báo lỗi ValueError và dừng lại trước khi kịp sửa bất kỳ phần tử nào.