room_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for room_number in range(1, room_count + 1):
        rows = int(input("Nhập số hàng ghế: "))
        seats = int(input("Nhập số ghế trên mỗi hàng: "))

        if rows <= 0 or seats <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if rows > 10 or seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        print("\nSơ đồ chỗ ngồi:")

        for i in range(rows):
            print("*" * seats)