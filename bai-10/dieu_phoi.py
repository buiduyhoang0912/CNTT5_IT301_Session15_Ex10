"""Thứ tự lấy hàng cho kho Lazada theo mức ưu tiên và giờ đặt."""

LABELS = ["Hỏa tốc", "Nhanh", "Tiêu chuẩn"]
PRIORITY_RANKS = {label.lower(): rank for rank, label in enumerate(LABELS)}


def priority_rank(label):
    """Hạng của mức ưu tiên (0 = Hỏa tốc, 1 = Nhanh, 2 = Tiêu chuẩn), không phân biệt hoa thường và khoảng trắng; sai thì -1."""
    if not isinstance(label, str):
        return -1
    return PRIORITY_RANKS.get(label.strip().lower(), -1)


def time_to_minutes(text):
    """Đổi "HH:MM" (00:00 đến 23:59) ra số phút từ 0 giờ; sai dạng thì -1."""
    if not isinstance(text, str) or len(text) != 5 or text[2] != ":":
        return -1
    if any(char not in "0123456789" for char in text[:2] + text[3:]):
        return -1

    hours = int(text[:2])
    minutes = int(text[3:])
    if hours > 23 or minutes > 59:
        return -1
    return hours * 60 + minutes


def dispatch_order(orders):
    """Các dòng thứ tự lấy hàng: đơn hợp lệ đã xếp, rồi các dòng "Bỏ qua ..." theo thứ tự nhận."""
    if not orders:
        return ["Không có đơn"]

    valid_orders = []
    skipped = []
    for code, priority, time_text in orders:
        rank = priority_rank(priority)
        if rank == -1:
            skipped.append(
                f"Bỏ qua {code}: mức ưu tiên '{priority}' không hợp lệ"
            )
            continue

        minutes = time_to_minutes(time_text)
        if minutes == -1:
            skipped.append(f"Bỏ qua {code}: giờ '{time_text}' không hợp lệ")
            continue

        key = (rank, minutes, code)
        valid_orders.append((key, LABELS[rank], time_text))

    # Insertion sort is O(v^2) worst case and O(v) when valid orders are already ordered.
    for i in range(1, len(valid_orders)):
        current = valid_orders[i]
        j = i - 1
        while j >= 0 and valid_orders[j][0] > current[0]:
            valid_orders[j + 1] = valid_orders[j]
            j -= 1
        valid_orders[j + 1] = current

    result = [
        f"{key[2]} | {label} | {time_text}"
        for key, label, time_text in valid_orders
    ]
    return result + skipped


if __name__ == "__main__":
    orders = [("LZ1001", "Tiêu chuẩn", "08:05"), ("LZ1002", "Nhanh", "08:20"),
              ("LZ1003", " hỏa tốc ", "08:40"), ("LZ1004", "Nhanh", "07:55"),
              ("LZ1005", "Siêu tốc", "08:00"), ("LZ1006", "Hỏa tốc", "08:40"),
              ("LZ1007", "Nhanh", "25:10"), ("LZ0999", "Hỏa tốc", "08:40")]
    for line in dispatch_order(orders):
        print(line)
    print(dispatch_order([]))
