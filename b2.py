# Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
# Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?
# Vì sao transaction.split("-") là sai?
# Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch như thế nào?
# Vì sao cần .strip() lại từng phần sau khi split()?
# Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền?

transaction ="  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction.strip()

parts = transaction.split("-")

student_name = parts[0].title()
course_code = parts[1]
amount = parts [2]
status = parts[3].upper()

print( "Học viên:", student_name)
print( "Khoa học:", course_code)
print("So tiên:", amount, "VND")
print( "Trạng thái:", status)


# Phân tích :
# Thứ nhất :transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu là do thuộc tính vốn có của strip() là tạo ra một chuỗi mới chứ không thực hiện thay đổi gia trị gốc 
# Thứ 2: Đúng ra chuỗi cần được phân tách bằng 2 khoảng trắng 2 bên và 1 dấu | ở giữa nhưng bài lại dùng "-"
# Thứ 3: transaction.split("-") nó sai bởi vì trong chuỗi không không có ký tự "-"
# Thứ 4: Dữ liệu trong parts bị lệch rất nhiều v không chính xác , part chạy bị lỗi luôn không hiển thị được 
# Tại vì mới chỉ cắt các phần ra tại ký tự  | chứ chưa loại bỏ khoảng trắng 
# Vì nếu không chuyển đổi amount thành số phép cộng sẽ thành cộng chuỗi số chứ không phải số tự nhiên 

# code

transaction ="  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

new_transaction = transaction.strip()

parts = new_transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts [2].strip())
status = parts[3].strip().upper()

print( "Học viên:", student_name)
print( "Khoa học:", course_code)
print("Số tiên:", amount, "VND")
print( "Trạng thái:", status)
