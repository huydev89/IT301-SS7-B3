from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    print("\n===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình\n2. Chèn điểm dừng\n3. Xóa điểm dừng\n4. Sắp lại lộ trình\n5. Thoát")


def read_pos(prompt):
    s = input(prompt).strip()
    if s.isdigit() or (len(s) > 1 and s[0] == "-" and s[1:].isdigit()):
        return int(s)
    return "Vị trí phải là số nguyên"


def main():
    route = make_route()
    while True:
        show_menu()
        c = input("Chọn chức năng (1-5): ").strip()
        if c == "1":
            if not route:
                print("Lộ trình đang trống.")
            else:
                parts = []
                for i in range(len(route)):
                    parts.append(f"{i + 1}. {route[i]}")
                print(" -> ".join(parts))
        elif c == "2":
            pos = read_pos("Vị trí chèn: ")
            ten = input("Tên điểm dừng: ")
            if type(pos) == str:
                print(f"Lỗi: {pos}")
            else:
                kq = insert_stop(route, pos, ten)
                if type(kq) == str:
                    print(f"Lỗi: {kq}")
                else:
                    print(f"Đã chèn vào vị trí {pos} (dịch {kq} điểm).")
        elif c == "3":
            pos = read_pos("Vị trí xóa: ")
            if type(pos) == str:
                print(f"Lỗi: {pos}")
            else:
                kq = remove_stop(route, pos)
                if type(kq) == str:
                    print(f"Lỗi: {kq}")
                else:
                    print(f"Đã xóa {kq[0]} (dịch {kq[1]} điểm).")
        elif c == "4":
            print("1. Đảo ngược lộ trình\n2. Bắt đầu từ điểm thứ k")
            sub = input("Chọn (1-2): ").strip()
            if sub == "1":
                print(f"Đã đảo ngược ({reverse_route(route)} lần đổi chỗ).")
            elif sub == "2":
                k = read_pos("Bắt đầu từ điểm thứ: ")
                if type(k) == str:
                    print(f"Lỗi: {k}")
                else:
                    kq = rotate_route(route, k)
                    if type(kq) == str:
                        print(f"Lỗi: {kq}")
                    else:
                        print(f"Đã xoay ({kq} lần đổi chỗ).")
            else:
                print("Lựa chọn không hợp lệ.")
        elif c == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
