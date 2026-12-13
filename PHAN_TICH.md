PHÂN TÍCH VÀ THIẾT KẾ

1. Input / Output
- 1: in lộ trình; rỗng báo trống.
- 2: nhập vị trí (1..n+1), tên (1..40 ký tự); chèn và báo số điểm dịch; sai -> Lỗi.
- 3: nhập vị trí (1..n); xóa và báo tên + số điểm dịch; rỗng/sai -> Lỗi.
- 4: 1 đảo ngược, 2 xoay từ k (1..n); báo số lần đổi chỗ; sai -> Lỗi.
- Menu: 1-5; sai nhập lại.

2. Luồng chương trình
Tạo route = make_route(), lặp đọc lựa chọn 1-4 chạy chức năng, 5 thoát, khác nhập lại.

3. Số điểm dịch (n điểm)
- Chèn: đầu = n, giữa ~ n/2, cuối = 0 -> O(n).
- Xóa: đầu = n - 1, giữa ~ n/2, cuối = 0 -> O(n).

4. Xoay bằng 3 lần đảo (5 điểm mẫu, k = 3)
- Đảo đầu (0..1): [Bến Thành, Kho Q1, Nhà thờ, Landmark 81, Thảo Điền]
- Đảo sau (2..4): [Bến Thành, Kho Q1, Thảo Điền, Landmark 81, Nhà thờ]
- Đảo cả (0..4): [Nhà thờ, Landmark 81, Thảo Điền, Kho Q1, Bến Thành]
Mỗi đoạn đảo 2 lần nên giữ nguyên thứ tự nội bộ và đổi chỗ 2 đoạn. Đổi chỗ ~n lần, bộ nhớ phụ O(1).
