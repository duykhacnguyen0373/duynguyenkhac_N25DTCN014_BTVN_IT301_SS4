def balance_after(principal, rate, years):
    # Số dư sau years năm. Mỗi năm: lãi = số dư đầu năm * rate // 100, cộng vào số dư.
    # Cơ sở: 0 năm thì số dư bằng số tiền gửi.
    if years == 0:
        return principal
    prev = balance_after(principal, rate, years - 1)  # số dư đầu năm thứ `years`
    return prev + prev * rate // 100


def history(principal, rate, years):
    # List số dư cuối mỗi năm, từ năm 0 (số tiền gửi ban đầu) đến năm years.
    # Chỉ cần years + 1 lời gọi: số dư mới tính từ phần tử cuối của lịch sử trước đó.
    if years == 0:
        return [principal]
    hist = history(principal, rate, years - 1)
    hist.append(hist[-1] + hist[-1] * rate // 100)
    return hist


print("Gửi 10.000.000đ, lãi 6%/năm, sau 1 năm:", balance_after(10000000, 6, 1))
print("Gửi 10.000.000đ, lãi 6%/năm, sau 3 năm:", balance_after(10000000, 6, 3))
print("Lịch sử 3 năm:", history(10000000, 6, 3))
print("Rút ngay trong năm đầu (0 năm):", balance_after(10000000, 6, 0))
