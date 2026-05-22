password = '123456'
count = 0

while True:
    input_password = input('\nNhập mật khẩu: ')

    if input_password == password:
        print('Đăng nhập thành công!')
        break
    else:
        print('Mật khẩu sai, vui lòng nhập lại!')
        count+=1

    if count == 3:
        print('Tài khoản đã bị khóa!')
        break