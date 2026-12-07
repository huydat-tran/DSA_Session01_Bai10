"""Tìm chuỗi ngày doanh thu tăng liên tiếp dài nhất của gian hàng trên Shopee."""


def longest_growth_streak(revenues):
    if not revenues:
        return (0, None, 0)

    current_length = 1
    current_start = 1
    max_length = 1
    best_start = 1
    comparisons = 0

    for i in range(1, len(revenues)):
        if revenues[i] > revenues[i - 1]:
            current_length += 1

            if current_length > max_length:
                max_length = current_length
                best_start = current_start

        else:
            current_length = 1
            current_start = i + 1

        comparisons += 1  # noqa: SIM113

    return (max_length, best_start, comparisons)


def streak_message(revenues):
    max_length, best_start, comparisons = longest_growth_streak(revenues)

    if not revenues:
        return "Chưa có dữ liệu doanh thu."

    if max_length < 2 or best_start is None:
        return "Chưa có hai ngày liên tiếp nào doanh thu tăng."

    end_day = best_start + max_length - 1

    return (
        f"Chuỗi tăng dài nhất: {max_length} ngày, "
        f"từ ngày {best_start} đến ngày {end_day}."
    )


if __name__ == "__main__":
    week = [12, 15, 15, 18, 21, 25, 20, 22, 30]
    print("Tháng 11:", longest_growth_streak(week))
    print(streak_message(week))
    print(streak_message([5, 7, 9, 3, 4, 6]))
    print(streak_message([9, 8, 6, 6, 2]))
    print(streak_message([4, 6, 2, 3, 5, 8]))
    print(streak_message([10]))
    print(streak_message([]))
    print("1.000 ngày:", longest_growth_streak(list(range(1000)))[2], "lần so sánh")
