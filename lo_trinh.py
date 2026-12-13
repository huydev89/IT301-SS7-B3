SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    return SAMPLE[:]


def check_name(name):
    name = name.strip()
    if not name or len(name) > 40:
        return None
    return name


def insert_stop(route, pos, name):
    n = len(route)
    if type(pos) is not int or pos < 1 or pos > n + 1:
        return f"Vị trí phải từ 1 đến {n + 1}"
    ten = check_name(name)
    if ten is None:
        return "Tên điểm dừng phải có từ 1 đến 40 ký tự"
    route.append("")
    shifts = 0
    for i in range(n, pos - 1, -1):
        route[i] = route[i - 1]
        shifts += 1
    route[pos - 1] = ten
    return shifts


def remove_stop(route, pos):
    n = len(route)
    if n == 0 or type(pos) is not int or pos < 1 or pos > n:
        return f"Vị trí phải từ 1 đến {n}"
    removed = route[pos - 1]
    shifts = 0
    for i in range(pos - 1, n - 1):
        route[i] = route[i + 1]
        shifts += 1
    route.pop()
    return removed, shifts


def reverse_range(route, i, j):
    swaps = 0
    while i < j:
        route[i], route[j] = route[j], route[i]
        i += 1
        j -= 1
        swaps += 1
    return swaps


def reverse_route(route):
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    n = len(route)
    if n == 0 or type(k) is not int or k < 1 or k > n:
        return f"Vị trí phải từ 1 đến {n}"
    s1 = reverse_range(route, 0, k - 2)
    s2 = reverse_range(route, k - 1, n - 1)
    s3 = reverse_range(route, 0, n - 1)
    return s1 + s2 + s3
