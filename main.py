# point_value_vnd là giá trị để quy đổi áp dụng chung,  nếu khao báo trong __init__ thì khi cập nhật ở chức năng 5 chỉ có 1 thẻ thay đổi
# is_valid_card_id là ham kiểm tra định dạng dùng @staticmethod không cần tạo object mới để kiểm tra, gọi trược tiếp luôn
# __point và __tier giúp bảo mật dữ liệu


class MemberCard:
    # Class Attribute
    point_value_vnd = 1000

    def __init__(self, card_id, customer_name):
        self.card_id = card_id
        self.customer_name = customer_name.title()
        self.__points = 0
        self.__tier = "Standard"

    # Property để đọc dữ liệu
    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # Static Method kiểm tra mã thẻ
    @staticmethod
    def is_valid_card_id(card_id):
        return card_id.startswith("RC") and len(card_id) == 4 and card_id[2:].isdigit()

    # Instance Method: tích điểm
    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned
        print(f"Số điểm được tích: {earned}")
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")
        return earned

    # Instance Method: đổi điểm
    def redeem_points(self, points_to_use):
        if points_to_use > 0 and points_to_use <= self.__points:
            self.__points -= points_to_use
            discount = points_to_use * MemberCard.point_value_vnd
            print(f"Đã trừ {points_to_use} điểm. Khách hàng được giảm giá {discount} VNĐ vào hóa đơn!")
            return discount
        else:
            print("Không thể đổi điểm! Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            return 0

    # Class Method: cập nhật tỷ giá
    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value
        print(f"Cập nhật tỷ giá thành công! Tỷ giá mới: 1 điểm = {cls.point_value_vnd} VNĐ")

    # Hiển thị thông tin thẻ
    def display_info(self):
        print(f"Mã: {self.card_id} | Tên: {self.customer_name:<15} | Điểm: {self.__points:<3} | Hạng: {self.__tier}")


cards_database = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]
cards_database[0]._MemberCard__points = 150
cards_database[0]._MemberCard__tier = "VIP"
cards_database[1]._MemberCard__points = 20

while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    print("======================================================")
    choice = input("Chọn chức năng (1-6): ")

    match choice:
        case "1":
            print("\n*** Danh sách thẻ thành viên ***")
            for i, card in enumerate(cards_database, 1):
                print(f"{i}. ", end="")
                card.display_info()

        case "2":
            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ: ")
            if not MemberCard.is_valid_card_id(card_id):
                print("Mã thẻ không hợp lệ! Phải có dạng RCxx.")
                continue
            if any(c.card_id == card_id for c in cards_database):
                print("Mã thẻ đã tồn tại trong hệ thống!")
                continue
            name = input("Nhập tên khách hàng: ")
            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)
            print("Đăng ký thẻ thành viên thành công!")
            new_card.display_info()
        case "3":
            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ")
            card = next((c for c in cards_database if c.card_id == card_id), None)
            if not card:
                print("Không tìm thấy thẻ!")
                continue
            bill = int(input("Nhập tổng tiền hóa đơn: "))
            card.earn_points(bill)
            card.display_info()
        case "4":
            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            card_id = input("Nhập mã thẻ: ")
            card = next((c for c in cards_database if c.card_id == card_id), None)
            if not card:
                print("Không tìm thấy thẻ!")
                continue
            points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
            card.redeem_points(points_to_use)
            card.display_info()
        case "5":
            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd} VNĐ")
            new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))
            MemberCard.update_point_value(new_value)
        case "6":
            print("Đá thoát chương trình !!!")
            break
        case _:
            print("Lựa chọn không hợp lệ !!!")
