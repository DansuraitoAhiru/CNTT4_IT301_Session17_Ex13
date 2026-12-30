"""Đếm số cặp chuyến vượt nhau trên tuyến FUTA: hai giải pháp."""


def count_overtakes_v1(arrivals):
    """Số cặp (i < j) mà chuyến i (xuất bến trước) đến nơi muộn hơn chuyến j; không sửa arrivals."""
    count = 0
    n = len(arrivals)
    for i in range(n):
        for j in range(i+1, n):
            if arrivals[i] > arrivals[j]:
                count += 1
    return count
# arrivals = ["20:40", "17:05", "21:55", "12:30", "12:05", "11:50"]
# print(count_overtakes_v1(arrivals))


def merge_count(arrivals):
    if len(arrivals) <= 1:
        return arrivals.copy(), 0
    mid = len(arrivals) // 2
    left, count_left = merge_count(arrivals[:mid])  # count_left: số cặp vượt nhau trong nửa trái
    right, count_right = merge_count(arrivals[mid:]) # count_right: số cặp vượt nhau trong nửa phải
    result = []
    i = 0
    j = 0
    count = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            count += len(left) - i # Đếm tất cả phần tử còn lại bên trái lớn hơn phần tử phải
            j+=1
    result += left[i:] + right[j:]
    return result, count+count_left+count_right


def count_overtakes_v2(arrivals):
    """Như count_overtakes_v1 nhưng làm theo cách khác; không sửa arrivals."""

    _, count = merge_count(arrivals)
    return count
# arrivals = ["20:40", "17:05", "21:55", "12:30", "12:05", "11:50"]
# print(count_overtakes_v2(arrivals))


def overtake_report(arrivals):
    """Dòng báo cáo cho list giờ đến theo thứ tự xuất bến, dùng giải pháp đã chọn."""

    if len(arrivals) == 0:
        return "Không có chuyến"

    count = count_overtakes_v2(arrivals)

    if count == 0:
        return "Không có cặp chuyến nào vượt nhau"

    total = len(arrivals) * (len(arrivals) - 1) // 2
    return f"Số cặp chuyến vượt nhau: {count} trên {total} cặp"
# arrivals = ["20:40", "17:05", "21:55", "12:30", "12:05", "11:50"]
# print(overtake_report(arrivals))


if __name__ == "__main__":
    arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print(count_overtakes_v1(arrivals), count_overtakes_v2(arrivals), "|", overtake_report(arrivals))
    print(overtake_report(["11:40", "12:05", "12:05", "13:00"]))
    print(overtake_report(["13:00", "12:00", "11:00"]))
    print(overtake_report([]), "|", overtake_report(["09:00"]))
    print("Dữ liệu gốc:", arrivals)
