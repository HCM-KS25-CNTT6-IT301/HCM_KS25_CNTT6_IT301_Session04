largest([]) lỗi IndexError vì code chỉ xét len == 1, list rỗng chạy xuống transactions[0]. Sửa thêm if len(transactions) == 0: return None.
[1, 2, 3] gọi 7 lần ([1,2,3] -> 2 lần [2,3] -> 4 lần [3]). [3, 2, 1] gọi 3 lần.
List tăng dần dài 10, 15, 20 gọi 1023, 32767, 1048575 lần. Giảm dần nhanh vì thỏa if là return luôn, không gọi lần 2.
Lưu max_con = largest(transactions[1:]) để gọi 1 lần. Sửa xong mất n lời gọi, thời gian O(n) (tính cả cắt lát là O(n^2)).
Lát cắt dài từ n-1 về 1, tổng copy n(n-1)/2 phần tử; vài trăm giao dịch chạy rất nhanh nên không ảnh hưởng.
Test: [] -> None; [50000] -> 50000; [10, 20, 30] -> 30; [10, 50, 20, 50] -> 50.