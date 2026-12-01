# Phân tích lỗi `months_to_goal`

## 1. Chạy tay (số dư 1.000.000đ, mục tiêu 5.000.000đ, góp 800.000đ)

Code cũ: `if balance == goal: return 0`, sau đó `months_to_goal(balance + monthly, ...) + 1` **không có `return`**.

| Tầng | Số dư | Giá trị trả về |
|------|-------------|----------------|
| 1 | 1.000.000 | `None` (chưa xong, chờ tầng 2) |
| 2 | 1.800.000 | `None` |
| 3 | 2.600.000 | `None` |
| 4 | 3.400.000 | `None` |
| 5 | 4.200.000 | `None` |
| 6 | 5.000.000 | `0` (đúng cơ sở) |

- Tầng 6 trả về `0`. Tầng 5 tính `0 + 1` nhưng **quên `return`**, nên hàm chạy hết thân và trả `None` ngầm định. Tầng 5 là tầng đầu tiên trả `None`, rồi tất cả các tầng trên cũng vậy.
- Tầng 4 nhận kết quả từ tầng 5 là `None`, thực hiện `None + 1` nên báo `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`.
- Cách sửa: thêm `return` ở bước đệ quy (hoặc dùng vòng lặp như bên dưới).

## 2. Số dư 0đ, mục tiêu 1.000.000đ, góp 300.000đ

Số dư đi qua 0, 300.000, 600.000, 900.000, 1.200.000, ... Số dư **vượt qua** mục tiêu mà không bao giờ **bằng** 1.000.000, nên `balance == goal` không bao giờ đúng. Đệ quy không dừng và báo `RecursionError`. Số dư đã vượt mục tiêu ngay từ đầu cũng bị tương tự.

Sửa cơ sở: `if balance >= goal: return 0`. Cơ sở này bao phủ cả trường hợp "bằng" lẫn "vượt".

## 3. Mức góp 0đ (hoặc âm)

Khi `monthly <= 0`, `balance + monthly` không bao giờ tăng, nên lời gọi đệ quy **không tiến về cơ sở** (đứng yên hoặc đi lùi), dẫn đến `RecursionError`.

Cần kiểm tra `if monthly <= 0: return None` đặt **sau** cơ sở `balance >= goal` (vì đã đủ tiền thì vẫn trả 0 dù góp 0đ) và **trước** mọi lời gọi đệ quy hoặc vòng lặp.

## 4. Mục tiêu 100 triệu, góp 50.000đ/tháng

Cần 100.000.000 / 50.000 = **2.000 tháng**, tức khoảng **2.001 tầng** đệ quy (gồm cả tầng cơ sở). Python mặc định chỉ cho khoảng 1.000 tầng (`sys.getrecursionlimit()`), nên vẫn báo `RecursionError` dù logic đã đúng.

## 5. Cách vòng lặp và so sánh bộ nhớ

```python
def months_to_goal(balance, goal, monthly):
    if balance >= goal:
        return 0
    if monthly <= 0:
        return None
    months = 0
    while balance < goal:
        balance += monthly
        months += 1
    return months
```

| Cách | Thời gian | Bộ nhớ phụ với n tháng |
|------|-----------|------------------------|
| Đệ quy | O(n) | **O(n)**: mỗi lời gọi chưa xong là một khung trên call stack |
| Vòng lặp | O(n) | **O(1)**: chỉ dùng vài biến `balance`, `months` |

## 6. Vì sao không dùng `sys.setrecursionlimit(100000)`

- Nó chỉ nâng "cầu chì" của Python, không giảm lượng bộ nhớ cần dùng: vẫn O(n) khung stack.
- Stack của chương trình C bên dưới có giới hạn riêng. Đặt giới hạn quá cao có thể làm **tiến trình crash (segmentation fault)** thay vì ném `RecursionError` có thể bắt được.
- Mục tiêu dài hạn (nhà, hưu trí) có thể cần hàng chục nghìn tháng, nên lúc nào cũng có số lớn hơn giới hạn đã đặt.
- Với bài toán đếm đơn giản này, vòng lặp vừa dễ đọc vừa an toàn.

## 7. Bốn bộ dữ liệu thử

| # | Tình huống | `balance` | `goal` | `monthly` | Kết quả mong đợi |
|---|-----------|-----------|--------|-----------|------------------|
| 1 | Số dư vượt mục tiêu | 6.000.000 | 5.000.000 | 800.000 | `0` |
| 2 | Góp vượt ở tháng cuối (5.000.000 - 1.000.000 = 4.000.000, góp 3.000.000/tháng) | 1.000.000 | 5.000.000 | 3.000.000 | `2` (sau tháng 2 số dư là 7.000.000, vượt mục tiêu) |
| 3 | Góp 0đ | 1.000.000 | 5.000.000 | 0 | `None` |
| 4 | Mục tiêu cần 20.000 tháng | 0 | 1.000.000.000 | 50.000 | `20000` |
