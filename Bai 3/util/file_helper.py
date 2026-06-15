import os
def check_file():
    if not os.path.exists('activation_logs'):
        os.mkdir('activation_logs')
        print('[SYSTEM] Thư mục aviation_logs chưa tồn tại. Đang tiến hành khởi tạo...')
    print('[SYSTEM] Tạo thư mục thành công!')