# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn `choice` (`str`) | Chuyển sang chức năng tương ứng (`1`–`5`) | Nhập ngoài `1`–`5` (VD: `x`, rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Xem giá khuyến mãi | Không nhập thêm | Công thức hiện tại và danh sách `Mã \| Tên \| Giá gốc -> Giá KM` | Không phát sinh lỗi (công thức mặc định `gia` luôn hợp lệ). |
|2. Đổi công thức | Chuỗi công thức `text` (`str`) | Chuẩn hóa khoảng trắng và in: `Đã áp dụng: <công thức>` | - Thiếu/thừa toán hạng, phần lạ, rỗng: `Lỗi: Biểu thức không hợp lệ`<br>- Chia cho 0: `Lỗi: Không chia được cho 0`<br>- Giá sau KM < 0: `Lỗi: Giá sau khuyến mãi của <mã> bị âm` (giữ công thức cũ). |
| 3. Thử công thức với một giá | - Chọn giải pháp `sub_choice` (`str`: `1` hoặc `2`)<br>- Công thức `text` (`str`)<br>- Giá gốc `raw_price` (`str` số nguyên $\ge 0$) | Tính theo giải pháp đã chọn và in: `Kết quả: <giá định dạng>` | - Chọn giải pháp sai (khác `1`, `2`): `Lựa chọn không hợp lệ.`<br>- Giá gốc không phải số nguyên $\ge 0$: `Lỗi: Giá gốc không hợp lệ`<br>- Công thức lỗi/chia 0: `Lỗi: Biểu thức không hợp lệ` hoặc `Lỗi: Không chia được cho 0` (xét từ trái sang phải). |
| 4. Đo so sánh hai giải pháp | Không nhập thêm (dùng `SIZES = (1000, 2000, 4000)`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | Không phát sinh lỗi. |
| 5. Thoát | Không nhập thêm | `Đã lưu công thức. Tạm biệt!` và thoát vòng lặp | Không phát sinh lỗi. |

## 2. Luồng chương trình

1. Khởi tạo đối tượng `shop = Shop()` (3 sản phẩm mẫu, công thức mặc định `"gia"`).
2. Bắt đầu vòng lặp vô hạn:
   - Hiển thị menu chính 5 chức năng.
   - Đọc lựa chọn `choice` của người dùng.
   - Nếu `choice == "1"`: Gọi `promo_prices(shop)` và in công thức cùng bảng giá từng sản phẩm.
   - Nếu `choice == "2"`: Nhập `text`, gọi `set_formula(shop, text)` trong khối `try...except ValueError` để cập nhật công thức hoặc in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: Nhập `sub_choice`; nếu hợp lệ (`1` hoặc `2`), nhập `text` và `raw_price` (kiểm tra số nguyên không âm), gọi `eval_v1` hoặc `eval_v2` trong khối `try...except ValueError` để in kết quả hoặc lỗi.
   - Nếu `choice == "4"`: Gọi `benchmark(SIZES)` và in bảng thời gian chạy (ms) của hai giải pháp.
   - Nếu `choice == "5"`: In lời chào tạm biệt và `break` kết thúc chương trình.
   - Trường hợp khác: In thông báo nhập sai menu chính và lặp lại.

## 3. Hai giải pháp

### Giải pháp 1 (`eval_v1` - Rút gọn dần danh sách)

Ý tưởng: Tách chuỗi thành danh sách `tokens`. Lặp khi danh sách còn nhiều hơn 1 phần tử: tìm toán tử đầu tiên từ trái sang phải tại vị trí `i`, lấy 2 toán hạng đứng ngay trước (`tokens[i-2]`, `tokens[i-1]`), tính kết quả bằng `apply` và tạo danh sách mới bằng cách ghép phần đầu, kết quả vừa tính và phần đuôi.
Chạy tay trên `gia 3 + 2 * 1 - 4 /` với `gia = 1000`:
  Ban đầu: `[1000, 3, '+', 2, '*', 1, '-', 4, '/']`
  Bước 1 (gặp `+` tại idx 2): tính `1000 + 3 = 1003` => `[1003, 2, '*', 1, '-', 4, '/']`
  Bước 2 (gặp `*` tại idx 2): tính `1003 * 2 = 2006` => `[2006, 1, '-', 4, '/']`
  Bước 3 (gặp `-` tại idx 2): tính `2006 - 1 = 2005` => `[2005, 4, '/']`
  Bước 4 (gặp `/` tại idx 2): tính `2005 // 4 = 501` => `[501]` => Trả về `501`.
Mã giả
  tokens = to_tokens(text, price)
  while len(tokens) > 1:
      tìm chỉ số i đầu tiên mà tokens[i] là toán tử
      nếu i < 2 hoặc tokens[i-2], tokens[i-1] không phải số: báo lỗi INVALID
      res = apply(tokens[i], tokens[i-2], tokens[i-1])
      tokens = tokens[:i-2] + [res] + tokens[i+1:]
  nếu tokens[0] không phải số: báo lỗi INVALID
  trả về tokens[0]

### Giải pháp 2

Ý tưởng: Duyệt `tokens` một lượt với một `stack`. Gặp số thì đẩy vào `stack`; gặp toán tử thì lấy 2 số trên đỉnh (`b` trước, `a` sau), tính `apply(op, a, b)` rồi đẩy lại vào `stack`. Cuối cùng `stack` phải còn đúng 1 phần tử.
Chạy tay (`gia 3 + 2 * 1 - 4 /`, `gia = 1000`):**
   `1000`, `3` => `[1000, 3]`
   `+` => `1000 + 3 = 1003` => `[1003]`
   `2` => `[1003, 2]`
   `*` => `1003 * 2 = 2006` => `[2006]`
   `1` => `[2006, 1]`
   `-` => `2006 - 1 = 2005` => `[2005]`
   `4` => `[2005, 4]`
   `/` => `2005 // 4 = 501` => `[501]` => Kết quả `501`.
Mã giả:
  tokens = to_tokens(text, price)
  stack = []
  for token in tokens:
      if token là toán tử:
          if len(stack) < 2: báo lỗi INVALID
          b = stack.pop(); a = stack.pop()
          stack.append(apply(token, a, b))
      else:
          stack.append(token)
  if len(stack) != 1: báo lỗi INVALID
  trả về stack[0]

## 4. So sánh

# 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n^2) | O(n) |
| Bộ nhớ phụ | O(n) | O(n) |
| Độ dễ đọc | Trực quan như tính tay rút gọn | Gọn, chuẩn thuật toán Stack |
| Dễ bảo trì | Khó hơn do quản lý chỉ số cắt ghép | Dễ bảo trì, rõ ràng |
| Phù hợp công thức dài | Kém (chậm rõ rệt) | Tốt (200.001 phần < 0.1s) |

Phiên bản Python, máy đo: Python 3.14

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 6.3 | 0.4 |
| 2.000 | 23.1 | 0.8 |
| 4.000 | 90.8 | 1.4 |

Lựa chọn và lý do: Chọn Giải pháp 2 (`eval_v2`) vì độ phức tạp O(n) nhanh vượt trội, không tốn chi phí sao chép mảng lặp lại và code gọn, dễ bảo trì.
