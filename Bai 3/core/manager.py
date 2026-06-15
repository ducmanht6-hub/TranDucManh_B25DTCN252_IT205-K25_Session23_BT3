def add_flights(list):
    print('--- Tiếp nhận chuyến bay mới ---')
    New_flight_id = input('Nhập mã chuyến bay: ').strip().upper()
    for i in list:
        if New_flight_id == i['flight_id']:
            print('Lỗi: Mã chuyến bay đã tồn tại,vui lòng nhập mã chuyến bay khác')
            return
    passenger_on_flight = input('Nhập số lượng hành khách:')
    while not passenger_on_flight.isdigit():
        print('Vui lòng nhập số lượng hành khách bằng số')
        passenger_on_flight = input('Nhập số lượng hành khách:')
    date_flight = input('Nhập thời gian cất cánh(yyyy-MM-ĐD HH:MM:SS):')
    try:
        time_flight = input('Nhập số phút bay:')
        while not time_flight.isdigit():
            print('Vui lòng số thời gian bay bằng số')
            time_flight = input('Nhập số phút bay:')
    except ValueError:
        print('Lỗi dữ liệu')
    list.append({
        'flight_id':New_flight_id,
        'passengers':int(passenger_on_flight),
        'depart_time':date_flight,
        'duration_min':int(time_flight)
    })
    print('Đã thêm chuyến bay mới thành công')