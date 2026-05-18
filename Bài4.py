# (1) Phân tích :
# input: nhập vào mã bệnh nhân (string) , nhiệt độ cơ thể (Float) , Nhịp tim(int)
# Output: nhận ra được mã bệnh nhân là dạng chuỗi "...", nhiệt độ cơ thể là dạng x.x ví dụ như 37.5 có dấu '.', nhịp tim là dạng số nguyên X ví dụ như 85

# có 2 cách ép kiểu dữ liệu là : ép ngay tại khi cho người dùng nhập ở input luôn : int(input())
# cách 2: a = input() -> vẫn biến a đó xuống dòng a = int(a)

# chọn giải pháp 2
print("---KẾT QUẢ CHUẨN HÓA DỮ LIỆU---");
patient_id = input("Mã bệnh nhân: ");
temperature = input("Nhập nhiệt độ cơ thể: ");
heartbeat = input("Nhập Nhịp tim: ");

temperature = float(temperature);
heartbeat = int(heartbeat);


print("---Kết quả chuẩn hóa---");
print("Mã bệnh nhân: ", patient_id);
print("Nhiệt độ cơ thể: ", temperature , "độ C");
print(f"=> Kiểu dữ liệu bệnh nhân ghi nhận: {type(temperature)}");

print("Nhịp tim: ", heartbeat , "nhịp/phút");
print(f"=> Kiểu dữ liệu bệnh nhân ghi nhận: {type(heartbeat)}");
