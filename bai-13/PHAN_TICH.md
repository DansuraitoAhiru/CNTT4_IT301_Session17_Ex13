# Đề xuất và phân tích giải pháp: số cặp chuyến vượt nhau

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `count_overtakes_v1` | ds khung giờ của chuyến đi (list) | Số cặp chuyến vượt nhau | List rỗng hoặc 1 phần tử: trả về `0`; giờ bằng nhau: không tính |
| `count_overtakes_v2` | ds khung giờ của chuyến đi (list)| Số cặp chuyến vượt nhau | List rỗng hoặc 1 phần tử: trả về `0`; giờ bằng nhau: không tính |
| `overtake_report` | ds khung giờ của chuyến đi (list) | Chuỗi thông báo số cặp vượt nhau trên tổng số cặp | List rỗng: `"Không có chuyến"`; không có cặp vượt nhau: `"Không có cặp chuyến nào vượt nhau"` |

Cả hai giải pháp đều không làm thay đổi danh sách đầu vào. Vì giờ có định dạng `"HH:MM"` và luôn có hai chữ số nên có thể so sánh trực tiếp bằng chuỗi.

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

**Ý tưởng:** Dùng hai vòng lặp i và j để kiểm tra từng cặp chuyến, nếu chuyến xuất bến trước lại đến muộn hơn chuyến xuất bến sau thì tăng biến đếm lên 1

**Minh họa:**

```text
arrivals = ["12:00", "11:00", "13:00"]

So sánh:
12:00 > 11:00 → Có 1 cặp vượt nhau
12:00 > 13:00 → Không
11:00 > 13:00 → Không

Kết quả: 1
```

**Giải thuật từng bước:**

1. Khởi tạo `count = 0`
2. Dùng vòng lặp `i` duyệt từng chuyến
3. Dùng vòng lặp `j` bắt đầu từ `i + 1`
4. Nếu `arrivals[i] > arrivals[j]` thì tăng `count`
5. Trả về `count`

**Độ phức tạp:** O(n²), vì xấu nhất phải kiểm tra gần như tất cả các cặp phần tử của cả 2 vòng lặp

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

**Ý tưởng:** Dùng Merge Sort để chia danh sách thành hai nửa, đếm số cặp vượt nhau trong từng nửa, sau đó đếm thêm các cặp vượt nhau giữa hai nửa khi trộn, khi hai nửa đã được sắp xếp tăng dần, nếu phần tử bên trái lớn hơn phần tử bên phải đang xét thì tất cả phần tử còn lại bên trái đều lớn hơn phần tử bên phải đó

**Minh họa:**

```text
left  = ["17:05", "20:40", "21:55"]
right = ["11:50", "12:05", "12:30"]

Lấy 11:50:
Có 3 phần tử bên trái lớn hơn → cộng 3

Lấy 12:05:
Có 3 phần tử bên trái lớn hơn → cộng 3

Lấy 12:30:
Có 3 phần tử bên trái lớn hơn → cộng 3

count_merge = 3 + 3 + 3 = 9
```

**Giải thuật từng bước:**

1. Nếu danh sách có không quá một phần tử thì trả về danh sách và số cặp bằng `0`
2. Chia danh sách thành hai nửa
3. Gọi đệ quy để sắp xếp và đếm số cặp trong nửa trái (`count_left`)
4. Gọi đệ quy để sắp xếp và đếm số cặp trong nửa phải (`count_right`)
5. Trộn hai nửa đã sắp xếp:
   - Nếu `left[i] <= right[j]`, lấy phần tử bên trái
   - Nếu `left[i] > right[j]`, lấy phần tử bên phải và cộng `len(left) - i` vào `count_merge`
6. Ghép các phần tử còn lại
7. Trả về danh sách đã sắp xếp và tổng `count_left + count_right + count_merge`

**Độ phức tạp:** O(n log n) vì chia danh sách thành các nửa khoảng log(n) và đệ quy lặp lại n lần cho đến khi về trường hợp cơ sở

## 4. Số phép so sánh và số đo

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1,000 | 499,500 | 8,675 | 32.281 | 3.879 |
| 2,000 | 1,999,000 | 19,397 | 145.344 | 4.686 |
| 4,000 | 7,998,000 | 42,798 | 582.834 | 12.443 |

**Phiên bản Python, máy đo:** 3.14.5, Windows-11-10.0.22631-SP0

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(1) | O(n log n) tính cả các lát cắt và danh sách trộn trong cách cài đặt này |
| Kết quả đo | Số phép so sánh tăng rất nhanh khi n tăng | Số phép so sánh tăng chậm hơn; thời gian chạy phù hợp với dữ liệu lớn |
| Dễ đọc, dễ bảo trì | Dễ hiểu, chỉ cần hai vòng lặp | Khó hiểu hơn vì phải tạo ra hẳn 1 hàm riêng để merge sort, rất lằng nhằng |
| Phù hợp bối cảnh | Phù hợp kiểm tra số lượng chuyến nhỏ | Phù hợp khi cần xử lý hàng chục nghìn chuyến |

## 6. Lựa chọn và lý do

Chọn giải pháp 2 – Merge Sort cho hàm `overtake_report()`

Lý do: có độ phức tạp O(n log n), nhanh hơn O(n²) khi dữ liệu lớn, có thể đếm nhiều cặp vượt nhau cùng lúc khi trộn hai nửa đã sắp xếp

## 7. Chạy tay ví dụ sáu chuyến

**Dữ liệu ban đầu:** arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]

**Bước 1: Chia danh sách**

```text
[11:40, 12:05, 11:55] | [12:30, 12:05, 11:50]
```

**Bước 2: Đếm trong từng nửa**

```text
Nửa trái:
[11:40, 11:55, 12:05]

Có 1 cặp vượt nhau: 12:05 > 11:55

Nửa phải:
[11:50, 12:05, 12:30]

Có 2 cặp vượt nhau:
12:30 > 12:05
12:30 > 11:50
12:05 > 11:50
```

**Bước 3: Đếm giữa hai nửa khi trộn**

```text
left  = [11:40, 11:55, 12:05]
right = [11:50, 12:05, 12:30]

11:40 <= 11:50 → Lấy bên trái
11:55 > 11:50  → Cộng 2
12:05 > 11:50  → Cộng 1
12:05 = 12:05  → Không tính cặp bằng nhau
```

Có 3 cặp vượt nhau giữa hai nửa

**Bước 4: Tổng kết**

```text
count_left  = 1
count_right = 3
count_merge = 3

Tổng = 1 + 3 + 3 = 7
```

Kết quả đúng của dữ liệu này là 7 cặp vượt nhau trên 15 cặp có thể có. gốc vẫn được giữ nguyên sau khi chạy hai giải pháp.
