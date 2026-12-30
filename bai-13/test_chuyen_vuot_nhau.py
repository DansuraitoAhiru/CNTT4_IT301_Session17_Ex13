import random
import time
import pytest
from chuyen_vuot_nhau import count_overtakes_v1, count_overtakes_v2, overtake_report

SOLUTIONS = [count_overtakes_v1, count_overtakes_v2]


@pytest.mark.parametrize("count", SOLUTIONS)
def test_kich_ban(count):
    assert count(["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]) == 6


@pytest.mark.parametrize("count", SOLUTIONS)
def test_bang_nhau_khong_tinh_va_dao_nguoc(count):
    assert count(["11:40", "12:05", "12:05", "13:00"]) == 0
    assert count(["13:00", "12:00", "11:00", "10:00"]) == 6
    assert count([]) == 0 and count(["09:00"]) == 0


@pytest.mark.parametrize("count", SOLUTIONS)
def test_khong_sua_dau_vao_va_ngau_nhien(count):
    rng = random.Random(17)
    for _ in range(100):
        data = ["%02d:%02d" % (rng.randint(10, 13), rng.choice((0, 15, 30, 45))) for _ in range(rng.randint(0, 25))]
        copy = list(data)
        expected = sum(1 for i in range(len(data)) for j in range(i + 1, len(data)) if data[i] > data[j])
        assert count(data) == expected and data == copy


def test_bao_cao():
    assert overtake_report(["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]) == "Số cặp chuyến vượt nhau: 6 trên 15 cặp"
    assert overtake_report([]) == "Không có chuyến"
    assert overtake_report(["09:00"]) == "Không có cặp chuyến nào vượt nhau"


def test_20000_chuyen_trong_2_giay():
    rng = random.Random(9)
    data = ["%02d:%02d" % (rng.randint(0, 23), rng.randint(0, 59)) for _ in range(20000)]
    start = time.perf_counter()
    line = overtake_report(data)
    assert time.perf_counter() - start < 2, "quá chậm"
    assert line.startswith("Số cặp chuyến vượt nhau:")


# import random
# import timeit
# import platform
# import sys
# from chuyen_vuot_nhau import count_overtakes_v2, count_overtakes_v1, merge_count

# # Tạo dữ liệu cố định để so sánh công bằng
# rng = random.Random(17)

# def tao_du_lieu(n):
#     return [
#         "%02d:%02d" % (
#             rng.randint(0, 23),
#             rng.randint(0, 59)
#         )
#         for _ in range(n)
#     ]


# # Đếm phép so sánh của giải pháp 1
# def dem_v1(arrivals):
#     return len(arrivals) * (len(arrivals) - 1) // 2

# # Đếm phép so sánh của giải pháp 2
# def dem_v2(arrivals):
#     if len(arrivals) <= 1:
#         return 0

#     mid = len(arrivals) // 2

#     left = arrivals[:mid]
#     right = arrivals[mid:]

#     count = dem_v2(left) + dem_v2(right)

#     left, _ = merge_count(arrivals[:mid])
#     right, _ = merge_count(arrivals[mid:])

#     i = 0
#     j = 0

#     while i < len(left) and j < len(right):
#         count += 1

#         if left[i] <= right[j]:
#             i += 1
#         else:
#             j += 1

#     return count

# print("Python:", sys.version.split()[0])
# print("Máy đo:", platform.platform())

# print("| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |")
# print("|---|---:|---:|---:|---:|")

# for n in [1000, 2000, 4000]:
#     data = tao_du_lieu(n)

#     count1 = dem_v1(data)
#     count2 = dem_v2(data)

#     time1 = timeit.repeat(
#         lambda: count_overtakes_v1(data),
#         repeat=3,
#         number=1
#     )

#     time2 = timeit.repeat(
#         lambda: count_overtakes_v2(data),
#         repeat=3,
#         number=1
#     )

#     ms1 = sum(time1) / len(time1) * 1000
#     ms2 = sum(time2) / len(time2) * 1000

#     print(
#         f"| {n:,} | {count1:,} | {count2:,} "
#         f"| {ms1:.3f} | {ms2:.3f} |"
#     )
