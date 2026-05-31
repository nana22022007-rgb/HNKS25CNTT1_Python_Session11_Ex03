"""
a. Input / Output
    Input
        Lựa chọn menu: int
        Mã sản phẩm: str
        Tên sản phẩm: str
        Giá sản phẩm: int
        Số lượng sản phẩm: int
    Output
        Hiển thị danh sách sản phẩm.
        Thông báo thêm, sửa, xóa thành công.
        Thông báo lỗi khi dữ liệu không hợp lệ.
        Thông báo thoát chương trình.   

    Thiết kế thuật toán (Pseudocode)
Khởi tạo danh sách sản phẩm

Lặp vô hạn:
    Hiển thị menu
    Nhập lựa chọn

    Nếu lựa chọn = 1:
        Hiển thị danh sách sản phẩm

    Nếu lựa chọn = 2:
        Nhập thông tin sản phẩm
        Chuẩn hóa mã sản phẩm
        Kiểm tra trùng mã
        Kiểm tra giá và số lượng
        Thêm sản phẩm

    Nếu lựa chọn = 3:
        Nhập mã sản phẩm
        Chuẩn hóa mã
        Tìm sản phẩm
        Nếu tồn tại:
            Cập nhật thông tin
        Ngược lại:
            Báo không tìm thấy

    Nếu lựa chọn = 4:
        Nhập mã sản phẩm
        Chuẩn hóa mã
        Tìm sản phẩm
        Nếu tồn tại:
            Xóa sản phẩm
        Ngược lại:
            Báo không tìm thấy

    Nếu lựa chọn = 5:
        In thông báo thoát
        Kết thúc chương trình

    Ngược lại:
        Báo lựa chọn không hợp lệ
"""

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i, product in enumerate(product_list, start=1):
                print(
                    f"{i}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()

        duplicate = False

        for product in product_list:
            if product["product_id"] == product_id:
                duplicate = True
                break

        if duplicate:
            print("Mã sản phẩm bị trùng")
        else:
            product_name = input("Nhập tên sản phẩm: ")

            try:
                price = int(input("Nhập giá sản phẩm: "))
                quantity = int(input("Nhập số lượng sản phẩm: "))

                if price <= 0 or quantity <= 0:
                    print("Giá/Số lượng không hợp lệ")
                else:
                    product_list.append({
                        "product_id": product_id,
                        "product_name": product_name,
                        "price": price,
                        "quantity": quantity
                    })
                    print("Thêm sản phẩm thành công")

            except ValueError:
                print("Giá/Số lượng không hợp lệ")

    elif choice == "3":
        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                product_name = input("Nhập tên mới: ")

                try:
                    price = int(input("Nhập giá mới: "))
                    quantity = int(input("Nhập số lượng mới: "))

                    if price <= 0 or quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                    else:
                        product["product_name"] = product_name
                        product["price"] = price
                        product["quantity"] = quantity
                        print("Cập nhật thành công")

                except ValueError:
                    print("Giá/Số lượng không hợp lệ")

                break

        if not found:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == "4":
        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                product_list.remove(product)
                found = True
                print("Xóa sản phẩm thành công")
                break

        if not found:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")