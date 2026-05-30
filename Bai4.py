product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")

            for i in range(len(product_list)):
                quantity = product_list[i]["quantity"]

                if quantity == 0:
                    status = "Hết hàng"
                elif quantity <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(f"{i + 1}. Mã SP: {product_list[i]['product_id']} | Tên: {product_list[i]['product_name']} | Giá: {product_list[i]['price']} | Tồn kho: {product_list[i]['quantity']} | Đã bán: {product_list[i]['sold']} | Trạng thái: {status}")

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                quantity_buy = input("Nhập số lượng khách mua: ")

                if not quantity_buy.isdigit() or int(quantity_buy) <= 0:
                    print("Số lượng mua không hợp lệ")
                    break

                quantity_buy = int(quantity_buy)

                if quantity_buy > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                    break

                product["quantity"] -= quantity_buy
                product["sold"] += quantity_buy

                total_money = quantity_buy * product["price"]

                print("Bán hàng thành công")
                print(f"Khách cần thanh toán: {total_money}")

                break

        if found == False:
            print("Không tìm thấy sản phẩm cần bán")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                add_quantity = input("Nhập số lượng nhập thêm: ")

                if not add_quantity.isdigit() or int(add_quantity) <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                    break

                add_quantity = int(add_quantity)

                product["quantity"] += add_quantity

                print("Nhập kho thành công")
                print(f"Tồn kho mới: {product['quantity']}")

                break

        if found == False:
            print("Không tìm thấy sản phẩm cần nhập kho")

    elif choice == "4":
        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

        total_revenue = 0
        total_sold = 0

        best_seller_name = ""
        best_seller_quantity = 0

        for i in range(len(product_list)):
            revenue = product_list[i]["price"] * product_list[i]["sold"]

            print(f"{i + 1}. {product_list[i]['product_name']} | Đã bán: {product_list[i]['sold']} | Doanh thu: {revenue}")

            total_revenue += revenue
            total_sold += product_list[i]["sold"]

            if product_list[i]["sold"] > best_seller_quantity:
                best_seller_quantity = product_list[i]["sold"]
                best_seller_name = product_list[i]["product_name"]

        if total_sold == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller_name}")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")