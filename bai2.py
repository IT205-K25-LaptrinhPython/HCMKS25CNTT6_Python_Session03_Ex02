# Dò luồng thực thi (Trace code) khi nhập số ngày công = 0:
# Trình biên dịch chạy tới dòng nhập liệu, biến working_days được gán giá trị là 0.
# Kiểm tra điều kiện if working_days == 0:. Điều kiện này trả về True.
# Chương trình đi vào trong khối if và thực thi lệnh: In ra màn hình dòng "CẢNH BÁO: Nhân viên nghỉ cả tháng...".
# Sau khi chạy xong khối lệnh if, luồng thực thi của chương trình tiếp tục 
# đi xuống tuần tự các dòng code ngay bên dưới khối if đó.
# Biến bonus_amount vẫn được tính toán: 0 * 200000 = 0.
# Lệnh print gửi email được kích hoạt, in ra thông báo trớ trêu: chúc mừng nhận 0 VNĐ.

# Giải thích tại sao hệ thống vẫn tiếp tục chạy xuống phần tính thưởng và gửi email dù đã vào nhánh cảnh báo.
# Lệnh if trong đoạn code cũ chỉ làm nhiệm vụ: "Thấy ngày công = 0 thì in ra dòng cảnh báo", chứ nó không 
# hề có lệnh chặn hay yêu cầu chương trình dừng lại.
# Do quy luật của máy tính là luôn đọc lệnh từ trên xuống dưới, nên sau khi in cảnh báo xong, nó coi 
# như đã xong việc với cái if đó và cứ thế chạy tuồn tuột xuống các dòng code tính tiền phía dưới.

# Vấn đề trong cấu trúc điều kiện của vòng lặp:
# Đoạn code hiện tại mắc lỗi logic luồng điều khiển (control flow). Lệnh if ở đây chỉ làm nhiệm 
# vụ "nếu bằng 0 thì in ra cảnh báo", chứ nó không làm nhiệm vụ ngăn chặn các đoạn code tính tiền 
# và gửi email phía dưới. Khối code tính tiền đang được đặt tự do trong vòng lặp, do đó nó mặc định 
# chạy với mọi nhân viên bất kể ngày công là bao nhiêu.

print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")
for emplyee_number in range(1,4):
    print("--- Đang xử lý nhân viên số", emplyee_number,"---")
    working_days = int(input("Nhập số ngày công trong tháng: "))
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("-----------------------------------------------")
        continue
    bonus_amount = working_days * 200000
    print("-> Đã gửi Email: Chúc mừng nhận được",bonus_amount,"VNĐ tiền thưởng!")
    print("-----------------------------------------------")
print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")