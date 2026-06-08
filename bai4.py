"""
Input:Mã sản phẩm: str
    Số lượng mua: int
    Số lượng nhập kho: int
Output:Danh sách sản phẩm và trạng thái tồn kho
    Thông báo bán hàng hoặc nhập kho thành công
    Báo cáo doanh thu
    Thông báo lỗi khi dữ liệu không hợp lệ

giải pháp:Dùng list để lưu danh sách sản phẩm
    Mỗi sản phẩm là một dictionary
    Dùng while để hiển thị menu liên tục
    Dùng for để tìm sản phẩm theo mã
    Dùng strip() và upper() để chuẩn hóa mã sản phẩm
    Khi bán hàng:
        Kiểm tra sản phẩm tồn tại
        Kiểm tra số lượng mua hợp lệ
        Trừ tồn kho và cộng số lượng đã bán
    Khi nhập kho:
        Kiểm tra sản phẩm tồn tại
        Cộng thêm số lượng tồn kho
    Khi xem doanh thu:
        Tính doanh thu = giá x số lượng đã bán
        Tính tổng doanh thu
        Tìm sản phẩm bán chạy nhất

Luồng :
    1. Hiển thị danh sách sản phẩm
       - Xác định trạng thái tồn kho

    2. Bán sản phẩm
       - Nhập mã sản phẩm
       - Kiểm tra tồn tại
       - Kiểm tra số lượng mua
       - Cập nhật tồn kho và số lượng đã bán

    3. Nhập kho
       - Nhập mã sản phẩm
       - Kiểm tra tồn tại
       - Kiểm tra số lượng nhập
       - Cập nhật tồn kho

    4. Báo cáo doanh thu
       - Tính doanh thu từng sản phẩm
       - Tính tổng doanh thu
       - Tìm sản phẩm bán chạy nhất

    5. Thoát chương trình

    Nếu nhập sai:
       Thông báo lỗi và hiển thị lại menu
"""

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
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm")
    print("3. Nhập thêm hàng")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            for i in range(len(product_list)):
                product = product_list[i]

                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{i+1}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                quantity = input("Nhập số lượng khách mua: ")

                if not quantity.isdigit() or int(quantity) <= 0:
                    print("Số lượng mua không hợp lệ")
                    break

                quantity = int(quantity)

                if quantity > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                    break

                product["quantity"] -= quantity
                product["sold"] += quantity

                total = quantity * product["price"]

                print("Thanh toán:", total)
                break

        if not found:
            print("Không tìm thấy sản phẩm cần bán")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                quantity = input("Nhập số lượng nhập thêm: ")

                if not quantity.isdigit() or int(quantity) <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                    break

                product["quantity"] += int(quantity)

                print("Nhập kho thành công")
                break

        if not found:
            print("Không tìm thấy sản phẩm cần nhập kho")

    elif choice == "4":

        total_revenue = 0
        best_seller = ""
        max_sold = 0

        has_revenue = False

        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

        for i in range(len(product_list)):
            revenue = (
                product_list[i]["price"]
                * product_list[i]["sold"]
            )

            total_revenue += revenue

            if product_list[i]["sold"] > 0:
                has_revenue = True

            print(
                f"{i+1}. {product_list[i]['product_name']} | "
                f"Đã bán: {product_list[i]['sold']} | "
                f"Doanh thu: {revenue}"
            )

            if product_list[i]["sold"] > max_sold:
                max_sold = product_list[i]["sold"]
                best_seller = product_list[i]["product_name"]

        if not has_revenue:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("Tổng doanh thu:", total_revenue)
            print("Sản phẩm bán chạy nhất:", best_seller)

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")