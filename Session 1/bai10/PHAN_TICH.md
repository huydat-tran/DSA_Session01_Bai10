# Phân tích và thiết kế: chuỗi ngày doanh thu tăng liên tiếp

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `longest_growth_streak(revenues)` | `revenues`: danh sách số nguyên hoặc số thực (`list[int/float]`) | Tuple `(độ dài chuỗi tăng dài nhất, ngày bắt đầu, số lần so sánh)` | Danh sách rỗng: `(0, None, 0)`; một phần tử: `(1, 1, 0)`; không có chuỗi tăng: `(1, 1, n-1)` |
| `streak_message(revenues)` | `revenues`: danh sách số nguyên hoặc số thực (`list[int/float]`) | Chuỗi thông báo về chuỗi tăng dài nhất | Danh sách rỗng: `"Chưa có dữ liệu doanh thu."`; không có ít nhất hai ngày tăng liên tiếp: `"Chưa có hai ngày liên tiếp nào doanh thu tăng."` |

**Quy tắc:**
- Chuỗi tăng phải có ít nhất hai ngày liên tiếp.
- Doanh thu ngày sau phải lớn hơn ngày trước. Bằng nhau không được tính là tăng.
- Nếu có nhiều chuỗi cùng độ dài lớn nhất, chọn chuỗi xuất hiện sớm nhất.
- Ngày bắt đầu được tính từ 1, không phải chỉ số danh sách bắt đầu từ 0.

## 2. Các biến cần giữ và thời điểm cập nhật chuỗi dài nhất

| Biến | Ý nghĩa | Thời điểm cập nhật |
|---|---|---|
| `current_length` | Độ dài chuỗi tăng hiện tại | Tăng 1 nếu doanh thu hôm nay lớn hơn hôm trước; đặt lại 1 nếu không tăng |
| `current_start` | Ngày bắt đầu chuỗi tăng hiện tại | Cập nhật khi chuỗi hiện tại bị ngắt |
| `max_length` | Độ dài chuỗi tăng dài nhất | Cập nhật khi `current_length > max_length` |
| `best_start` | Ngày bắt đầu chuỗi tăng dài nhất | Cập nhật cùng lúc với `max_length` |
| `comparisons` | Số lần so sánh hai ngày liên tiếp | Tăng 1 sau mỗi vòng lặp |

**Nguyên tắc cập nhật:**

Chỉ cập nhật `max_length` và `best_start` khi tìm thấy chuỗi dài hơn chuỗi tốt nhất trước đó.

Sử dụng `>` thay vì `>=` để nếu có nhiều chuỗi bằng độ dài, chương trình giữ lại chuỗi xuất hiện sớm nhất.

## 3. Bảng chạy tay trên ví dụ ở mục 1

Dữ liệu đầu vào:

```python
revenues = [12, 15, 15, 18, 21, 25, 20, 22, 30]
```

| Ngày | Doanh thu | Tăng so với hôm trước? | `current_length` | `current_start` | `max_length` | `best_start` |
|---:|---:|---|---:|---:|---:|---:|
| 1 | 12 | - | 1 | 1 | 1 | 1 |
| 2 | 15 | Có | 2 | 1 | 2 | 1 |
| 3 | 15 | Không | 1 | 3 | 2 | 1 |
| 4 | 18 | Có | 2 | 3 | 2 | 1 |
| 5 | 21 | Có | 3 | 3 | 3 | 3 |
| 6 | 25 | Có | 4 | 3 | 4 | 3 |
| 7 | 20 | Không | 1 | 7 | 4 | 3 |
| 8 | 22 | Có | 2 | 7 | 4 | 3 |
| 9 | 30 | Có | 3 | 7 | 4 | 3 |

**Kết quả:**

```python
(4, 3, 8)
```

Chuỗi tăng dài nhất có 4 ngày, bắt đầu từ ngày 3 và kết thúc ngày 6. Có 9 ngày nên cần đúng 8 lần so sánh.

## 4. Mã giả

### Hàm `longest_growth_streak(revenues)`

```text
FUNCTION longest_growth_streak(revenues):

    IF revenues rỗng:
        RETURN (0, None, 0)

    Khởi tạo:
        current_length = 1
        current_start = 1
        max_length = 1
        best_start = 1
        comparisons = 0

    FOR i từ 1 đến phần tử cuối:

        IF revenues[i] > revenues[i - 1]:

            current_length = current_length + 1

            IF current_length > max_length:
                max_length = current_length
                best_start = current_start

        ELSE:
            current_length = 1
            current_start = i + 1

        comparisons = comparisons + 1

    RETURN (max_length, best_start, comparisons)
```

### Hàm `streak_message(revenues)`

```text
FUNCTION streak_message(revenues):

    IF revenues rỗng:
        RETURN "Chưa có dữ liệu doanh thu."

    Gọi longest_growth_streak(revenues)

    IF max_length < 2:
        RETURN "Chưa có hai ngày liên tiếp nào doanh thu tăng."

    end_day = best_start + max_length - 1

    RETURN thông báo về chuỗi tăng dài nhất
```

## 5. Độ phức tạp

| Cách làm | Thời gian | Bộ nhớ phụ | Số bước với 1.000 ngày tăng đều |
|---|---|---|---|
| Xét mọi ngày bắt đầu | O(n²) | O(1) nếu không tạo danh sách phụ | 499.500 lần so sánh |
| Duyệt một lượt | O(n) | O(1) | 999 lần so sánh |

**Xét mọi ngày bắt đầu:**

Với mỗi ngày, tiếp tục kiểm tra các ngày phía sau để tìm chuỗi tăng.

Số lần so sánh trong trường hợp tăng đều:

\[
(n-1)+(n-2)+...+1 = \frac{n(n-1)}{2}
\]

Với 1.000 ngày:

\[
\frac{1000 \times 999}{2} = 499500
\]

Do đó, độ phức tạp thời gian là O(n²).

**Duyệt một lượt:**

Mỗi phần tử chỉ được so sánh với phần tử đứng ngay trước nó đúng một lần.

Với 1.000 ngày:

\[
1000 - 1 = 999
\]

Do đó, độ phức tạp thời gian là O(n).

**Bộ nhớ phụ O(1):**

Chỉ sử dụng một số biến cố định để theo dõi chuỗi hiện tại và chuỗi dài nhất, không tạo thêm danh sách phụ.

## 6. Thêm chuỗi ngày giảm liên tiếp dài nhất

**Ý tưởng:**

Tương tự bài toán tìm chuỗi tăng liên tiếp, nhưng thay đổi điều kiện so sánh:

```python
revenues[i] < revenues[i - 1]
```

- Nếu doanh thu hôm nay nhỏ hơn hôm trước: chuỗi giảm hiện tại tăng thêm 1 ngày.
- Nếu doanh thu hôm nay lớn hơn hoặc bằng hôm trước: chuỗi giảm bị ngắt và đặt lại độ dài về 1.
- Khi tìm thấy chuỗi giảm dài hơn, cập nhật độ dài lớn nhất và ngày bắt đầu.

**Ví dụ:**

```python
revenues = [20, 18, 15, 17, 14, 12, 10, 13]
```

| Chuỗi | Các ngày | Độ dài |
|---|---|---:|
| Chuỗi giảm 1 | Ngày 1 → 3: `20 → 18 → 15` | 3 |
| Chuỗi giảm 2 | Ngày 4 → 7: `17 → 14 → 12 → 10` | 4 |

**Kết quả mong muốn:**

```python
(4, 4, 7)
```

Độ phức tạp vẫn giữ nguyên:
- Thời gian: O(n).
- Bộ nhớ phụ: O(1).
