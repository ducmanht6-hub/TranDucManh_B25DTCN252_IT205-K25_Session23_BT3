import math
def display_flight(list):
    print('----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----')
    for i,name in enumerate(list):
        water = math.ceil(name['passengers']/10)
        print(f'{i+1}. Mã: {name['flight_id']} | khởi hành: {name['depart_time']} | Số khách: {name['passengers']} | Dự phòng: {water} thùng nước')
