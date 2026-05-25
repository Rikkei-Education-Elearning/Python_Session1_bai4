# Bài toán yêu cầu nhập mã bệnh nhân, nhiệt độ cơ thể và nhịp tim.
# Dữ liệu nhập từ bàn phím bằng hàm input() nên ban đầu đều có kiểu string.
#
# Mã bệnh nhân giữ nguyên kiểu chuỗi vì chứa cả chữ và số.
# Nhiệt độ cơ thể cần chuyển sang float để có thể lưu các giá trị như 37.5.
# Nhịp tim cần chuyển sang int vì đây là số nguyên.
#
# Có thể làm theo 2 cách:
#
# Cách 1: ép kiểu ngay khi nhập
# temperature = float(input(...))
# heart_rate = int(input(...))
#
# Cách này ngắn gọn và ít biến hơn nhưng khi nhập sai dữ liệu
# sẽ khó kiểm tra giá trị ban đầu người dùng đã nhập là gì.
#
# Cách 2: nhập vào biến string trước rồi mới ép kiểu
# temperature_input = input(...)
# heart_rate_input = input(...)
#
# temperature = float(temperature_input)
# heart_rate = int(heart_rate_input)
#
# Cách này dùng nhiều biến hơn một chút nhưng dễ kiểm tra
# và xử lý lỗi nhập liệu hơn.
#
# Trong bài này chọn cách 2 vì phù hợp với môi trường bệnh viện,
# dữ liệu cần được kiểm tra kỹ trước khi đưa vào hệ thống.

# Chương trình chuẩn hóa dữ liệu bệnh nhân

print("=== HỆ THỐNG CHUẨN HÓA DỮ LIỆU BỆNH NHÂN ===")
patient_code = input("Nhập mã bệnh nhân: ")
temperature_input = input("Nhập nhiệt độ cơ thể (°C): ")
heart_rate_input = input("Nhập nhịp tim (bpm): ")

temperature = float(temperature_input)
heart_rate = int(heart_rate_input)

print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print("Mã bệnh nhân:", patient_code)
print("Nhiệt độ cơ thể:", temperature, "độ C")
print("→ Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))
print("Nhịp tim:", heart_rate, "nhịp/phút")
print("→ Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))
print("\nThông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối.")