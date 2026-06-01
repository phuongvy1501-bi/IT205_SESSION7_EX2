# student_name.strip không làm thay đổi biến student_name là bởi vì nó trả một bản sao của biến mà đã được loại bỏ khoảng trống chứ không làm thay đổi biến gốc.
# các cái .upper() .lower() cũng vậy đều chỉ trả về một bảng copy chứ không phải thay đổi biến gốc.
# muốn xử lý đúng, phải hứng kí tự đã được sửa lại vào trong 1 biến để in ra hoặc để các cái chuyển hóa trong phần in ra luôn 

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

print("Họ tên:", student_name.strip().title())
print("Mã học viên:", student_code.strip().upper())
print("Email:", email.strip().lower())