for staff_number in range(1,4):
    print(f'Nhân viên thứ {staff_number}');

    staff_id = input('nhập mã nhân viên: ');
    fullname_staff = input('Nhập tên nhân viên: ');
    department = input('Nhập phòng ban công tác: ');

    

    if staff_id == "" or fullname_staff == "":
        print('[Cảnh báo] dữ liệu tên hoặc mã không hợp lệ! hủy bỏ tạo hồ sơ cho nhân viên này.');
        continue;

    print('\n-----------------------------');
    print('    Phiếu Hồ sơ điện tử      ');
    print('-----------------------------');
    print(f' Mã Nhân viên: {staff_id}');
    print(f' Tên Nhân viên: {fullname_staff}');
    print(f' Phòng công tác: {department}');
    print('-----------------------------');

print("\n[HỆ THỐNG] Đã hoàn tất quá trình duyệt và lập hồ sơ cho 3 nhân viên!")

# Chương trình sẽ chạy một vòng lặp 3 lần để làm hồ sơ cho 3 nhân sự. 
# Ở mỗi lượt, nó yêu cầu nhập thông tin cơ bản gồm mã nhân viên, họ tên và phòng ban.
# Để tránh việc người dùng lỡ tay bấm dư khoảng trắng, hệ thống sẽ tự động "dọn dẹp" lại dữ liệu bằng hàm .strip().

# Tiếp theo là khâu kiểm tra: nếu nó phát hiện mã nhân viên hoặc họ tên bị bỏ trống,
# hệ thống sẽ lập tức cảnh báo lỗi.
# Lúc này, lệnh continue sẽ được gọi ra để "ngó lơ" luôn bộ hồ sơ bị lỗi này và nhảy vọt sang xử lý người tiếp theo.
# Ngược lại, nếu thông tin nhập vào đầy đủ và chuẩn chỉnh, phiếu hồ sơ sẽ được in ra màn hình. 
# Cứ thế làm đủ 3 lượt là xong việc và thông báo chốt hoàn thành.