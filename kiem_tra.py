import main
from lo_trinh import make_route, insert_stop, remove_stop, reverse_range, reverse_route, rotate_route

KEYS = ['1', '2', '2', 'Vincom Đồng Khởi', '2', '9', 'X', '3', '0', '4', '2', '3', '1', '4', '1', '3', 'abc', '2', '1', '', '4', '5', 'x', '5']


def no_shortcuts():
    src = open("lo_trinh.py", encoding="utf-8").read()
    for banned in (".insert(", ".pop(0", ".pop(pos", ".pop(i", "reverse(", "[::-1]", "reversed(", ":]", "[:"):
        if banned in src and banned != ":]" and banned != "[:":
            return f"không được dùng {banned}"
    return None


def check_insert():
    r = make_route()
    if insert_stop(r, 2, " Vincom Đồng Khởi ") != 4 or r[1] != "Vincom Đồng Khởi" or r[2] != "Chợ Bến Thành":
        return "chèn vị trí 2 sai"
    if insert_stop(r, 7, "Ga Sài Gòn") != 0 or r[-1] != "Ga Sài Gòn":
        return "chèn cuối sai"
    if insert_stop(r, 1, "Kho Quận 7") != 7 or r[0] != "Kho Quận 7":
        return "chèn đầu sai"
    if insert_stop(r, 10, "X") != "Vị trí phải từ 1 đến 9" or insert_stop(r, 0, "X") != "Vị trí phải từ 1 đến 9":
        return "lỗi vị trí chèn sai"
    if insert_stop(r, 1, "   ") != "Tên điểm dừng phải có từ 1 đến 40 ký tự" or len(r) != 8:
        return "lỗi tên trống sai"
    return no_shortcuts()


def check_remove():
    r = make_route()
    if remove_stop(r, 3) != ("Nhà thờ Đức Bà", 2) or r != ["Kho Quận 1", "Chợ Bến Thành", "Landmark 81", "Thảo Điền"]:
        return "xóa vị trí 3 sai"
    if remove_stop(r, 4) != ("Thảo Điền", 0):
        return "xóa cuối sai"
    if remove_stop(r, 4) != "Vị trí phải từ 1 đến 3" or remove_stop([], 1) != "Vị trí phải từ 1 đến 0":
        return "lỗi vị trí xóa sai"
    return no_shortcuts()


def check_reverse():
    r = make_route()
    if reverse_route(r) != 2 or r != make_route()[::-1] or reverse_route([]) != 0:
        return "đảo ngược lộ trình sai"
    x = [1, 2, 3, 4, 5, 6]
    if reverse_range(x, 1, 4) != 2 or x != [1, 5, 4, 3, 2, 6]:
        return "đảo đoạn sai"
    return None


def check_rotate():
    r = make_route()
    rotate_route(r, 3)
    if r != ["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]:
        return "xoay k=3 sai"
    r = make_route()
    rotate_route(r, 1)
    if r != make_route():
        return "xoay k=1 sai"
    r = make_route()
    rotate_route(r, 5)
    if r[0] != "Thảo Điền" or r[1] != "Kho Quận 1":
        return "xoay k=5 sai"
    if rotate_route(make_route(), 6) != "Vị trí phải từ 1 đến 5":
        return "lỗi vị trí xoay sai"
    return None


def check_big():
    r = list(range(200000))
    swaps = rotate_route(r, 100001)
    if (r[0], r[-1], swaps) != (100000, 99999, 200000):
        return f"xoay 200.000 điểm ra {(r[0], r[-1], swaps)}"
    return None


def check_cli():
    inputs = KEYS[:]
    out = []

    def fake_input(prompt=""):
        return inputs.pop(0)

    def fake_print(s=""):
        out.append(str(s))

    main.input = fake_input
    main.print = fake_print
    main.main()

    text = "\n".join(out)
    lines = [
        "1. Kho Quận 1 -> 2. Chợ Bến Thành", "Đã chèn vào vị trí 2 (dịch 4 điểm).", "Lỗi: Vị trí phải từ 1 đến 7",
        "Lỗi: Vị trí phải từ 1 đến 6", "Đã xoay (6 lần đổi chỗ).", "1. Chợ Bến Thành", "Đã đảo ngược (3 lần đổi chỗ).",
        "Lỗi: Vị trí phải là số nguyên", "Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự",
        "Lựa chọn không hợp lệ.", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Chúc tài xế giao hàng thuận lợi!",
    ]
    pos = 0
    for line in lines:
        k = text.find(line, pos)
        if k < 0:
            return f'thiếu "{line}"'
        pos = k + len(line)
    return None


CHECKS = [
    ("chèn điểm dừng, đếm số điểm dịch", check_insert),
    ("xóa điểm dừng, đếm số điểm dịch", check_remove),
    ("đảo ngược bằng hai chỉ số", check_reverse),
    ("xoay lộ trình tại chỗ", check_rotate),
    ("xoay 200.000 điểm", check_big),
    ("chạy thử main.py với các thao tác mẫu", check_cli),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        err = check()
        if err is None:
            print("ĐẠT      |", name)
            passed += 1
        else:
            print("CHƯA ĐẠT |", name, "-", err)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
