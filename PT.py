def Diagnosis_of_the_disease():
    # Nhận dữ liệu từ bán phím
    print(' --- NHẬP CHỈ SỐ BỆNH NHÂN ---')
    pr_id = input('Nhập mã bệnh nhân: ')

    # ép kiểu trực tiếp khi nhập liệu
    Temperature = float(input('Nhập nhiệt độ cơ thể: '))
    heart_rate = int(input('Nhập nhịp tim bệnh nhân: '))

    # kết quả đầu ra 
    print('\n --- KẾT QUẢ CHUẨN ĐOÁN DỮ LIỆU ---')
    print('Mã bệnh nhân: ', pr_id)
    print('Nhiệt độ cơ thể: ', Temperature, 'độ C')
    print('=> Kiểu dữ liệu hệ thống ghi nhận: ', type(Temperature))
    print('Nhịp tim: ', heart_rate, "nhịp/phút")
    print('=> Kiểu dữ liệu hệ thống ghi nhận: ', type(heart_rate))
    print('---------------------------------')
    print('Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối! ')
