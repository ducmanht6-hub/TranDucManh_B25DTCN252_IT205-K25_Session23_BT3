from datetime import datetime
from datetime import timedelta
def time_helper_ca(list):
    flag = False
    caculate_flight_id = input('Nhập mã chuyến bay cần tính:').strip().upper()
    for i in list:
        if caculate_flight_id == i['flight_id']:
            flag = True
            print(f'Thời gian chuyến bay {i['flight_id']} cất cánh lúc: {i['depart_time']}')
            time_ca = datetime.strptime(i['depart_time'],"%Y-%m-%d %H:%M:%S")
            final_eta = timedelta(minutes=i['duration_min'])
            eta = time_ca + final_eta
            print(f'-> Thời gian hạ cánh dự kiến (ETA): {eta}')
    if flag == False:
        print(f'Không tìm thấy mã chuyến bay{caculate_flight_id}')