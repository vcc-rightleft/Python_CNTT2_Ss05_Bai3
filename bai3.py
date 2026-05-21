so_phong = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if so_phong <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for i in range(1, so_phong + 1):
        print(f"\n--- Nhập dữ liệu cho Phòng {i} ---")
        
        so_hang = int(input("Nhập số hàng ghế: "))
        so_ghe = int(input("Nhập số ghế trên mỗi hàng: "))

        if so_hang > 10 or so_ghe > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break 

        if so_hang <= 0 or so_ghe <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue 

        print(f"\nSơ đồ chỗ ngồi Phòng {i}:")
        for j in range(so_hang):
            print("*" * so_ghe)