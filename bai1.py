full_name = input('Nhập vào họ và tên học viên: ');
student_id = input('Nhập vào mã học viên: ');
email = input('Nhập vào email liên hệ: ');

print('----THÔNG TIN HỌC VIÊN---');
print(f'Họ tên: {full_name.strip().title()}');
print(f'Mã học viên: {student_id.strip().upper()}');
print(f'Email: {email.strip().lower()}')