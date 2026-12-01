# Phân tích lỗi `balance_after` và `history`

## 1. Chạy tay `balance_after(10000000, 6, 3)` của mã cũ

Mã cũ: `years == 1` trả `principal + principal * rate // 100`, còn lại trả `balance_after(principal, rate, years - 1) + principal * rate // 100`.

| Tầng (`years`) | Giá trị trả về |
|----------------|----------------|
| 1 (cơ sở) | 10.000.000 + 600.000 = 10.600.000 |
| 2 | 10.600.000 + 600.000 = 11.200.000 |
| 3 | 11.200.000 + 600.000 = **11.800.000** |

- Lãi mỗi năm luôn được tính trên **số tiền gửi ban đầu** (`principal` = 10.000.000), tức lãi đơn, không phải trên số dư đầu năm.
- Năm 1 vẫn đúng vì số dư đầu năm 1 chính là `principal`.
- Đáp án đúng là 11.910.160, mã cũ thiếu 110.160đ.

## 2. Viết lại phần ghép theo lãi kép

```python
def balance_after(principal, rate, years):
    if years == 0:
        return principal
    prev = balance_after(principal, rate, years - 1)   # số dư đầu năm
    return prev + prev * rate // 100
```

Kiểm tra 3 năm:

| Năm | Số dư đầu năm | Lãi (làm tròn xuống) | Số dư cuối năm |
|-----|---------------|----------------------|----------------|
| 1 | 10.000.000 | 600.000 | 10.600.000 |
| 2 | 10.600.000 | 636.000 | 11.236.000 |
| 3 | 11.236.000 | 674.160 | **11.910.160** |

## 3. `years = 0`

Mã cũ chỉ có cơ sở ở `years == 1`. Với `years = 0`, lời gọi kế tiếp là `years = -1`, rồi -2, -3, ... đi mãi về phía số âm và không bao giờ chạm cơ sở, nên gặp `RecursionError`.

Sửa: đặt cơ sở là **đầu vào hợp lệ nhỏ nhất**, `if years == 0: return principal`. Khi đó `years = 1` đi qua bước đệ quy và vẫn ra đúng 10.600.000.

## 4. Chạy tay `history(10000000, 6, 2)` của mã cũ

| Tầng | Chuyện gì xảy ra |
|------|------------------|
| `years = 0` | Trả `[10000000]` (đúng) |
| `years = 1` | Gọi `[10000000].append(10600000)`: list được sửa tại chỗ nhưng `append` trả về **`None`**, nên tầng này `return None` |
| `years = 2` | Nhận `None` từ tầng 1, rồi gọi `None.append(...)` nên báo **`AttributeError`** |

Tầng 1 là tầng đầu tiên trả `None` (vì `return lst.append(x)`). Tầng 2 là tầng gây `AttributeError`.

## 5. Sửa `history`

```python
def history(principal, rate, years):
    if years == 0:
        return [principal]
    hist = history(principal, rate, years - 1)
    hist.append(hist[-1] + hist[-1] * rate // 100)
    return hist
```

Phải `append` trên biến riêng rồi `return` biến đó, không `return hist.append(...)`.

**Về số lời gọi:**
- Nếu sửa tối thiểu mà vẫn gọi `balance_after(principal, rate, years)` ở mỗi tầng thì mỗi tầng `k` tốn thêm `k + 1` lời gọi `balance_after`. Với `years = n`: `history` có n + 1 lời gọi, `balance_after` có 2 + 3 + ... + (n + 1) = n(n + 3) / 2 lời gọi, tổng cỡ **O(n²)**.
- Bản trên **không gọi lại `balance_after`**: số dư năm mới được tính thẳng từ phần tử cuối `hist[-1]` của lịch sử trước đó, nên chỉ cần **n + 1 lời gọi** (n lời gọi đệ quy cộng tầng cơ sở), tức O(n).

## 6. Vì sao phải làm tròn xuống từng năm

Ngân hàng làm tròn lãi **ngay trong năm đó** rồi cộng vào số dư. Số dư thực tế trong tài khoản luôn là số nguyên đồng, và lãi năm sau tính trên số dư đã làm tròn đó. Tính một lần ở cuối (`principal * (100 + rate)^years // 100^years`) bỏ qua phần lẻ bị cắt mỗi năm nên cho số lớn hơn.

Ví dụ khác nhau: **(10 đồng, 5%, 3 năm)**
- Làm tròn từng năm: lãi mỗi năm `10 * 5 // 100 = 0`, số dư vẫn là **10**.
- Tính một lần ở cuối: `10 * 105³ // 100³ = 11` (giá trị thực 11,576).

Ví dụ khác gần với thực tế hơn: (1.000 đồng, 3%, 10 năm) cho **1.336** (từng năm) so với **1.343** (một lần ở cuối).
