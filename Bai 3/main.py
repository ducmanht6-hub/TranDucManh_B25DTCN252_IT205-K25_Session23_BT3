flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120}, # Hà Nội - TP.HCM
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}   # Hà Nội - Vinh
]
from core.manager import add_flights
from core.logistic import display_flight
from util.time_helper import time_helper_ca
from util.file_helper import check_file
def main():
    while True:
        print("""
===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====
1. Hiển thị lịch trình và Thống kê hậu cần
2. Tiếp nhận chuyến bay mới
3. Tính thời gian hạ cánh dự kiến (ETA)
4. Khởi tạo thư mục lưu trữ log hệ thống
5. Thoát chương trình
==================================================
              """)
        choice = input('Nhập lựa chọn của bạn:')
        match choice:
            case '1':
                display_flight(flights)
            case '2':
                add_flights(flights)
            case '3':
                time_helper_ca(flights)
            case '4':
                check_file()
            case '5':
                break
main()