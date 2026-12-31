"""Đếm số bước của hai cách tìm giá vé trong danh sách đã xếp của Traveloka: tìm tuần tự và tìm nhị phân vị trí đầu tiên."""


def make_prices():
    """Có sẵn. Giá vé (nghìn đồng) của các chuyến Hà Nội - Đà Nẵng trong ngày, ĐÃ xếp tăng dần, có giá trùng."""
    return [890, 950, 950, 1120, 1250, 1250, 1250, 1490, 1680, 2150]


def parse_price(text):
    """Có sẵn. Giá vé là số nguyên từ 1 đến 99999 (nghìn đồng); trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 99999:
        raise ValueError("Giá vé phải là số nguyên từ 1 đến 99999")
    return int(t)


def linear_steps(prices, target):
    """Tìm tuần tự từ trái sang: trả (vị trí đầu tiên của target hoặc -1, số bước). Mỗi phần tử được đem so với target là một bước; gặp target thì dừng."""
    steps = 0
    for i, price in enumerate(prices):
        steps += 1
        if price == target:
            return i, steps
    return -1, steps


def binary_steps(prices, target):
    """Tìm nhị phân vị trí ĐẦU TIÊN của target: lo = 0, hi = số phần tử; lặp khi lo < hi với mid = (lo + hi) // 2, prices[mid] < target thì lo = mid + 1, ngược lại hi = mid. Mỗi vòng lặp là một bước. Trả (vị trí hoặc -1, số bước)."""
    lo = 0
    hi = len(prices)
    steps = 0

    while lo < hi:
        steps += 1
        mid = (lo + hi) // 2
        if prices[mid] < target:
            lo = mid + 1
        else:
            hi = mid

    if lo < len(prices) and prices[lo] == target:
        return lo, steps
    return -1, steps


def worst_case(size):
    """Trường hợp xấu nhất của tìm tuần tự: trả (prices, target) với prices gồm size giá 100, 110, 120, ... và target lớn hơn giá cuối 5 đơn vị (size = 0 thì target = 105)."""
    prices = [100 + 10 * i for i in range(size)]
    target = 105 if size == 0 else prices[-1] + 5
    return prices, target


def parse_sizes(text):
    """text dạng "1000 2000 4000": từ 2 đến 6 kích thước, kích thước đầu từ 1 đến 1000000, mỗi kích thước sau gấp đôi kích thước trước. Trả list int."""
    parts = text.strip().split()
    if not (2 <= len(parts) <= 6):
        raise ValueError("Cần từ 2 đến 6 kích thước")

    first = parts[0]
    if not first.isdigit() or not (1 <= int(first) <= 1000000):
        raise ValueError("Kích thước đầu phải là số nguyên từ 1 đến 1000000")

    sizes = [int(first)]
    for part in parts[1:]:
        expected = sizes[-1] * 2
        if not part.isdigit() or int(part) != expected:
            raise ValueError(f"Mỗi kích thước phải gấp đôi kích thước trước: cần {expected}")
        sizes.append(expected)

    return sizes


def step_table(sizes):
    """Với mỗi kích thước, lấy worst_case và đếm bước của hai cách tìm: trả list (kích thước, số bước tuần tự, số bước nhị phân)."""
    rows = []
    for size in sizes:
        prices, target = worst_case(size)
        _, lin_steps = linear_steps(prices, target)
        _, bin_steps = binary_steps(prices, target)
        rows.append((size, lin_steps, bin_steps))
    return rows