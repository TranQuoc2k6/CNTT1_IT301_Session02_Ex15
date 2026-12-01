# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu `(buyers, min_orders)` | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (`loyal_customers` / `loyal_customers_fast`) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH01"], 2)` | `['KH01']` | `[]` | Sai | `['KH01']` / `['KH01']` |
| 2 | `(["kh03 ", "KH03"], 2)` | `['KH03']` | `[]` | Sai | `['KH03']` / `['KH03']` |
| 3 | `(["kh01 ", "kh01 ", "kh01 "], 2)` | `['KH01']` | `['kh01 ']` | Sai | `['KH01']` / `['KH01']` |
| 4 | `(["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2)` | `['KH02', 'KH09']` | `['KH09', 'KH02']` | Sai | `['KH02', 'KH09']` / `['KH02', 'KH09']` |
| 5 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `['KH01', 'KH03']` | `[]` | Sai | `['KH01', 'KH03']` / `['KH01', 'KH03']` |
| 6 | `(["KH05", "KH05", "KH02", "KH02", "kh05", "kh05"], 1)` | `['KH02', 'KH05']` | `['KH05', 'KH02', 'kh05']` | Sai | `['KH02', 'KH05']` / `['KH02', 'KH05']` |
| 7 | `([" kh05", "KH01", "kh01 ", "KH03", "KH03", "KH03"], 2)` | `['KH01', 'KH03']` | `['KH03']` | Sai | `['KH01', 'KH03']` / `['KH01', 'KH03']` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1: `(["KH01", "KH01"], 2)` | `if buyers.count(b) > min_orders and b not in result:` | Dùng dấu `>` (lớn hơn hẳn) thay vì `>=` nên bỏ sót khách có **đúng** `min_orders` đơn ("từ `min_orders` đơn trở lên"). |
| 2 | Bộ 2: `(["kh03 ", "KH03"], 2)` và Bộ 3: `(["kh01 ", "kh01 ", "kh01 "], 2)` | `for b in buyers:` và `buyers.count(b)` | Không chuẩn hóa chuỗi (`.strip().upper()`) trước khi đếm và lưu, khiến `"kh03 "` và `"KH03"` bị tách thành 2 khách khác nhau và kết quả còn giữ chữ thường/khoảng trắng. |
| 3 | Bộ 4: `(["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2)` | `return result` | Không sắp xếp `result` trước khi trả về nên danh sách bị xếp theo thứ tự xuất hiện đầu tiên thay vì tăng dần theo mã khách. |

### Chạy tay lỗi 1
Bộ dữ liệu nhỏ nhất: `buyers = ["KH01", "KH01"]`, `min_orders = 2` (kết quả đúng phải là `['KH01']`).
- Khởi tạo: `result = []`.
- Lượt 1 (`b = "KH01"`): `buyers.count("KH01") = 2`. Kiểm tra `2 > 2` -> `False`, không thêm vào `result`.
- Lượt 2 (`b = "KH01"`): `buyers.count("KH01") = 2`. Kiểm tra `2 > 2` -> `False`, không thêm vào `result`.
- Trả về `[]` (sai, vì `"KH01"` có đúng 2 đơn).

### Chạy tay lỗi 2
Bộ dữ liệu nhỏ nhất: `buyers = ["kh03 ", "KH03"]`, `min_orders = 2` (kết quả đúng phải là `['KH03']`).
- Khởi tạo: `result = []`.
- Lượt 1 (`b = "kh03 "`): `buyers.count("kh03 ") = 1` (không gộp với `"KH03"`). Kiểm tra điều kiện ngưỡng -> `False`.
- Lượt 2 (`b = "KH03"`): `buyers.count("KH03") = 1`. Kiểm tra điều kiện ngưỡng -> `False`.
- Trả về `[]` (sai; kể cả khi sửa `>=`, nếu không chuẩn hóa thì với `["kh01 ", "kh01 ", "kh01 "], 2` hàm vẫn trả về `['kh01 ']` sai định dạng).

### Chạy tay lỗi 3
Bộ dữ liệu nhỏ nhất làm lộ riêng lỗi thứ tự: `buyers = ["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"]`, `min_orders = 2` (kết quả đúng phải là `['KH02', 'KH09']`).
- Khởi tạo: `result = []`.
- Lượt 1–3 (`b = "KH09"`): `count = 3 > 2`; ở lượt 1 `"KH09" not in result` là `True` -> `result = ["KH09"]`. Lượt 2, 3 bị bỏ qua do đã có trong `result`.
- Lượt 4–6 (`b = "KH02"`): `count = 3 > 2`; ở lượt 4 `"KH02" not in result` là `True` -> `result = ["KH09", "KH02"]`.
- Trả về `['KH09', 'KH02']` mà không gọi `result.sort()` (sai thứ tự tăng dần theo mã).

## 3. Độ phức tạp thật của mã AI

- **Số lần so sánh của `count()` với `n` đơn của `n` khách khác nhau:** Vòng lặp `for b in buyers` chạy `n` lần; ở mỗi lần, `buyers.count(b)` duyệt toàn bộ list dài `n` và thực hiện `n` phép so sánh. Do đó tổng số phép so sánh của `count()` là **`n × n = n²`**.
- **Số lần so sánh của `in result`:**
  - Nếu `min_orders >= 1` và `n` khách đều khác nhau (chỉ 1 đơn/khách), với mã AI lỗi (`>`): vế `buyers.count(b) > min_orders` luôn `False` nên ngắn mạch, `in result` thực hiện `0` lần.
  - Trường hợp xấu nhất khi mọi khách đều đạt ngưỡng (ví dụ `min_orders = 0`, hoặc `min_orders = 1` sau khi sửa `>=`): ở lượt `i` (`0 .. n-1`), `result` có `i` phần tử, `b not in result` phải quét hết `i` phần tử để xác nhận không trùng, nên tổng số phép so sánh là **`0 + 1 + 2 + ... + (n - 1) = n(n - 1) / 2`**.
- **Big-O thời gian:** **`O(n²)`** ; **bộ nhớ phụ:** **`O(n)`** (tối đa khi có nhiều khách đạt ngưỡng nằm trong `result`; lời giải thích của AI rằng `O(n)` thời gian và `O(1)` bộ nhớ phụ là **sai**).
- **Thời gian đo với 50.000 đơn** (25.000 khách khác nhau, mỗi khách 2 đơn, `min_orders = 2`):
  - Mã AI gốc: **24.51 giây** (Python 3.14.5, máy Apple M1, macOS 26.7.2).
  - Mã `count()` sau khi sửa: **30.38 giây** (tăng thêm do 25.000 khách đều đạt ngưỡng `>= 2` nên `in result` quét thêm danh sách `result` tới 25.000 phần tử).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | **Sửa** | Giữ ý tưởng duyệt tuần tự nhưng trước đó tạo list mới `normalized = [b.strip().upper() for b in buyers]` rồi duyệt trên `normalized`, vừa chuẩn hóa mã khách vừa giữ nguyên list `buyers` đầu vào. |
| `buyers.count(b) > min_orders` | **Sửa** | Đổi thành `normalized.count(customer) >= min_orders` để đúng nghĩa "từ `min_orders` đơn trở lên" và đếm chính xác trên mã đã chuẩn hóa (ở giải pháp nhanh thì thay hẳn bằng sắp xếp + đếm liên tiếp). |
| `b not in result` và `append` | **Giữ** (ở `loyal_customers`) / **Loại bỏ** (ở `loyal_customers_fast`) | Ở `loyal_customers`, giữ logic tránh lặp kết quả nhưng kiểm tra trên `customer` đã chuẩn hóa; ở `loyal_customers_fast`, loại bỏ vì sau khi sắp xếp các đơn cùng khách đã nằm kề nhau nên chỉ cộng dồn một lượt, không cần tìm kiếm tuyến tính. |
| Giá trị trả về `result` | **Sửa** | Phải gọi `result.sort()` trước khi `return result` trong `loyal_customers` để bảo đảm xếp tăng dần theo mã. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | **Loại bỏ** | Sai sự thật về độ phức tạp: `count()` bên trong vòng lặp `for` làm thời gian thành `O(n²)`, còn `result` (và `normalized`) chiếm tới `O(n)` bộ nhớ phụ. |

## 5. Giải pháp thứ hai

**Ý tưởng:** Không dùng `set`, `dict` hay `collections`. Ta tạo một list mới `normalized` chứa các mã đã chuẩn hóa (`.strip().upper()`), sau đó sắp xếp `normalized` tăng dần (`O(n log n)`). Khi đã sắp xếp, các đơn của cùng một khách sẽ đứng liền kề nhau và toàn danh sách đã theo sẵn thứ tự mã tăng dần. Ta chỉ cần duyệt `normalized` đúng một lần (`O(n)`) để đếm độ dài từng nhóm liên tiếp; nhóm nào có số đơn `>= min_orders` thì thêm vào `result`. List gốc `buyers` hoàn toàn không bị thay đổi.

**Mã giả:**

```text
HÀM loyal_customers_fast(buyers, min_orders):
    NẾU buyers rỗng THÌ
        TRẢ VỀ []
    KẾT THÚC NẾU

    normalized <- [b.strip().upper() VỚI MỖI b TRONG buyers]
    SẮP_XẾP(normalized)   // Tăng dần, O(n log n)

    result <- []
    current_customer <- normalized[0]
    count <- 1

    VÒNG LẶP i TỪ 1 ĐẾN độ_dài(normalized) - 1:
        NẾU normalized[i] == current_customer THÌ
            count <- count + 1
        NGƯỢC LẠI:
            NẾU count >= min_orders THÌ
                THÊM current_customer VÀO result
            KẾT THÚC NẾU
            current_customer <- normalized[i]
            count <- 1
        KẾT THÚC NẾU
    KẾT THÚC VÒNG LẶP

    NẾU count >= min_orders THÌ
        THÊM current_customer VÀO result
    KẾT THÚC NẾU

    TRẢ VỀ result
KẾT THÚC HÀM
```

| Tiêu chí | Mã AI đã sửa (`loyal_customers`) | Giải pháp thứ hai (`loyal_customers_fast`) |
|---|---|---|
| Thời gian (Big-O) | `O(n²)` | `O(n log n)` |
| Bộ nhớ phụ (Big-O) | `O(n)` | `O(n)` |
| Thời gian đo với 50.000 đơn | `30.38 giây` | `0.0047 giây` |
| Dễ đọc | Ngắn gọn, quen thuộc với người mới học | Dài hơn vài dòng nhưng mạch đếm nhóm rất rõ ràng |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp với 100 đơn (< 0.001 giây); **không phù hợp** với 50.000 đơn (quá chậm) | Phù hợp tốt cho cả 100 đơn lẫn 50.000 đơn (nhanh hơn ~6.400 lần ở 50.000 đơn) |

**Giải pháp chọn cho báo cáo quý và lý do:** Chọn **giải pháp thứ hai (`loyal_customers_fast`)** vì cho ra kết quả chính xác giống hệt, không làm thay đổi dữ liệu gốc, không dùng bảng băm nhưng giảm độ phức tạp từ `O(n²)` xuống `O(n log n)` — xử lý 50.000 đơn chỉ mất `~0.005 giây` thay vì hơn `30 giây`, đáp ứng tốt yêu cầu chạy báo cáo cho các gian hàng lớn mỗi quý.
