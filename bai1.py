student_name = " nguYEn vAn a "
student_code = " rk-001-python "
email =" Student01@GMAIL.COM "

# student_name.strip()
# student_name.title()

# student_code.strip()
# student_code.upper()

# email.strip()
# email.lower()

# print("Họ tên:", student_name)
# print("Mã học viên:", student_code)
# print("Email:", email)

# (1) Phân tích lỗi
# student_name.strip() không làm biến student_name thay đổi.
# student_name.title() không tạo ra "Nguyen Van A" vì kết quả không được gán lại
# student_code.upper() không chuyển thành chữ hoa vì không gán lại.
# email.lower() không chuyển thành chữ thường vì không gán lại.

# (2) Sửa lỗi

student_name = student_name.strip()
student_name = student_name.title()
student_code = student_code.strip()
student_code = student_code.upper()

email = email.strip()
email = email.lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)
