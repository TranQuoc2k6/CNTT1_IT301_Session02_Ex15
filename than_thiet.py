"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết (đã phản biện và sửa)."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Chuẩn hóa sang chữ hoa, bỏ khoảng trắng hai đầu trên bản sao mới để không sửa list buyers.
    # Vẫn giữ cách đếm bằng count() theo yêu cầu; độ phức tạp thật: thời gian O(n^2), bộ nhớ phụ O(n).
    normalized = [b.strip().upper() for b in buyers]
    result = []
    for customer in normalized:
        if normalized.count(customer) >= min_orders and customer not in result:
            result.append(customer)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai: sắp xếp bản sao đã chuẩn hóa rồi đếm các phần tử giống nhau liên tiếp."""
    if not buyers:
        return []

    # Tạo bản sao đã chuẩn hóa (không sửa list buyers) và sắp xếp: O(n log n) thời gian, O(n) bộ nhớ phụ
    normalized = [b.strip().upper() for b in buyers]
    normalized.sort()

    # Duyệt đúng 1 lần để đếm số đơn liên tiếp của từng khách: O(n)
    # Vì normalized đã sắp xếp tăng dần, result tự động đúng thứ tự tăng dần theo mã.
    result = []
    current_customer = normalized[0]
    count = 1
    for i in range(1, len(normalized)):
        if normalized[i] == current_customer:
            count += 1
        else:
            if count >= min_orders:
                result.append(current_customer)
            current_customer = normalized[i]
            count = 1

    if count >= min_orders:
        result.append(current_customer)
    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH01"], 2),
        (["kh03 ", "KH03"], 2),
        (["kh01 ", "kh01 ", "kh01 "], 2),
        (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH05", "KH05", "KH02", "KH02", "kh05", "kh05"], 1),
        ([" kh05", "KH01", "kh01 ", "KH03", "KH03", "KH03"], 2),
    ]
    for idx, (buyers, min_orders) in enumerate(test_cases, 1):
        print(f"Bộ {idx} | ngưỡng={min_orders} | dữ liệu={buyers}")
        print("  loyal_customers     :", loyal_customers(buyers, min_orders))
        print("  loyal_customers_fast:", loyal_customers_fast(buyers, min_orders))
