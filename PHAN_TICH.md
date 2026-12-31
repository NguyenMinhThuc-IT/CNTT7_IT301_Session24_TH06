# Phân tích và thiết kế: đếm bước tìm giá vé Traveloka

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem danh sách giá** | Chọn `"1"` (`str`). | In danh sách `prices` và dòng `Có 10 chuyến`. | — |
| **2. Tìm một giá vé** | Chọn `"2"`, nhập giá vé (`str`). | `Giá <t>: tuần tự <place> sau <s1> bước \| nhị phân <place> sau <s2> bước`. | `Lỗi: Giá vé phải là số nguyên từ 1 đến 99999`. |
| **3. Bảng số bước xấu nhất** | Chọn `"3"`, nhập dãy kích thước gấp đôi (`str`). | Từng dòng `n = <n> \| tuần tự <s1> bước \| nhị phân <s2> bước` và dòng tổng kết `Gấp đôi n: tuần tự tăng 2.00 lần, nhị phân thêm 1 bước`. | `Lỗi: Cần từ 2 đến 6 kích thước`, `Lỗi: Kích thước đầu phải là số nguyên từ 1 đến 1000000`, `Lỗi: Mỗi kích thước phải gấp đôi kích thước trước: cần <k>`. |
| **4. Thoát & Menu sai** | Chọn `"4"` hoặc ngoài `1..4`. | `Tạm biệt!` rồi thoát. | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`. |

## 2. Luồng chương trình

1. Khởi tạo danh sách giá `prices = make_prices()` (10 chuyến đã xếp tăng dần).
2. Vòng lặp `while True`: in menu, đọc `choice`, rẽ nhánh bằng `match choice:`:
   - `case "1":` in danh sách giá và số chuyến.
   - `case "2":` kiểm tra giá qua `parse_price`, gọi đồng thời `linear_steps` và `binary_steps`, in vị trí (đánh số từ `1` qua hàm `place`) và số bước.
   - `case "3":` kiểm tra dãy kích thước qua `parse_sizes`, gọi `step_table(sizes)`, in bảng và tính tỉ lệ tăng khi gấp đôi `n`.
   - `case "4":` in `Tạm biệt!` và `break`.
   - `case _:` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Chạy tay `binary_steps`

Danh sách: `prices = [890, 950, 950, 1120, 1250, 1250, 1250, 1490, 1680, 2150]` (`len = 10`)

| Giá cần tìm | Bước | `lo` | `hi` | `mid` | `prices[mid]` | Nhánh |
|---|---|---|---|---|---|---|
| `1250` | 1 | `0` | `10` | `5` | `1250` | `1250 >= 1250` $\rightarrow$ `hi = 5` |
| `1250` | 2 | `0` | `5` | `2` | `950` | `950 < 1250` $\rightarrow$ `lo = 3` |
| `1250` | 3 | `3` | `5` | `4` | `1250` | `1250 >= 1250` $\rightarrow$ `hi = 4` |
| `1250` | 4 | `3` | `4` | `3` | `1120` | `1120 < 1250` $\rightarrow$ `lo = 4` (dừng, trả `(4, 4)`) |
| `1000` | 1 | `0` | `10` | `5` | `1250` | `1250 >= 1000` $\rightarrow$ `hi = 5` |
| `1000` | 2 | `0` | `5` | `2` | `950` | `950 < 1000` $\rightarrow$ `lo = 3` |
| `1000` | 3 | `3` | `5` | `4` | `1250` | `1250 >= 1000` $\rightarrow$ `hi = 4` |
| `1000` | 4 | `3` | `4` | `3` | `1120` | `1120 >= 1000` $\rightarrow$ `hi = 3` (dừng, `prices[3] != 1000` $\rightarrow$ trả `(-1, 4)`) |

## 4. Vì sao ra vị trí đầu tiên

Thuật toán duy trì bất biến: **mọi phần tử có chỉ số `< lo` đều nhỏ hơn hẳn `target`**, còn **mọi phần tử có chỉ số `>= hi` đều lớn hơn hoặc bằng `target`**.
- Khi `prices[mid] >= target`, ta **không dừng ngay** mà gán `hi = mid` để tiếp tục thu hẹp sang nửa trái nhằm tìm xem còn phần tử `target` nào đứng trước `mid` hay không.
- Khi vòng lặp kết thúc (`lo == hi`), `lo` chính là vị trí **đầu tiên** có thể chứa `target`. Kiểm tra `lo < len(prices) and prices[lo] == target` sẽ trả đúng vị trí đầu tiên nếu tồn tại, hoặc `-1` nếu không có.

## 5. Bảng số bước và kết luận độ phức tạp

| `n` | Tuần tự | Nhị phân |
|---|---|---|
| `1000` | `1000` | `9` |
| `2000` | `2000` | `10` |
| `4000` | `4000` | `11` |
| `8000` | `8000` | `12` |
| `250000` | `250000` | `17` |
| `500000` | `500000` | `18` |
| `1000000` | `1000000` | `19` |

- **Kết luận:** Mỗi khi kích thước dữ liệu `n` gấp đôi, **tìm tuần tự tăng gấp 2.00 lần** ($O(n)$), trong khi **tìm nhị phân chỉ tăng thêm đúng 1 bước** ($O(\log n)$). Với 1.000.000 chuyến bay, tìm nhị phân chỉ cần 19 bước so với 1.000.000 bước của tìm tuần tự.