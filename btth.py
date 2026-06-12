import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

menu = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

gio_hang = []


class ItemNotFoundError(Exception):
    pass


class InvalidQuantityError(Exception):
    pass


def xem_menu():
    print("\nTHỰC ĐƠN")

    for ma in menu:
        print(
            ma,
            "-",
            menu[ma]["name"],
            "-",
            f"{menu[ma]['price']:,}",
            "VNĐ"
        )


def them_mon():
    try:
        ma = input(
            "Nhập mã đồ uống: "
        ).upper().strip()

        if ma not in menu:
            raise ItemNotFoundError

        sl = int(
            input("Nhập số lượng: ")
        )

        if sl <= 0:
            raise InvalidQuantityError

        gio_hang.append(
            {
                "ma": ma,
                "sl": sl
            }
        )

        logging.info(
            f"Added {sl} of {ma} to order"
        )

        print(
            "Đã thêm",
            sl,
            "x",
            menu[ma]["name"]
        )

    except ValueError:
        print(
            "Vui lòng nhập số lượng là số!"
        )

        logging.error(
            "ValueError - Invalid quantity input"
        )

    except ItemNotFoundError:
        print(
            "Mã đồ uống không hợp lệ!"
        )

        logging.warning(
            f"ItemNotFoundError - Code: {ma}"
        )

    except InvalidQuantityError:
        print(
            "Số lượng phải lớn hơn 0!"
        )

        logging.warning(
            f"InvalidQuantityError - Quantity: {sl}"
        )


def xem_gio_hang():
    if len(gio_hang) == 0:
        print("Giỏ hàng trống")
        return

    tong = 0

    print("\nGIỎ HÀNG")

    for item in gio_hang:
        ma = item["ma"]
        sl = item["sl"]

        gia = menu[ma]["price"]

        thanh_tien = gia * sl

        tong = tong + thanh_tien

        print(
            ma,
            menu[ma]["name"],
            "SL:",
            sl,
            "Tiền:",
            thanh_tien
        )

    print(
        "Tổng tiền:",
        f"{tong:,}",
        "VNĐ"
    )


def thanh_toan():
    if len(gio_hang) == 0:
        print("Giỏ hàng trống")
        return

    tong = 0

    for item in gio_hang:
        tong = tong + (
            menu[item["ma"]]["price"]
            * item["sl"]
        )

    print(
        "Tổng tiền:",
        f"{tong:,}",
        "VNĐ"
    )

    xac_nhan = input(
        "Thanh toán? (y/n): "
    )

    if xac_nhan == "y":
        print("Thanh toán thành công")

        logging.info(
            "Checkout successful"
        )

        gio_hang.clear()

    elif xac_nhan == "n":
        print("Đã hủy")

    else:
        print("Lựa chọn không hợp lệ")


while True:
    print("\n1. Xem thực đơn")
    print("2. Thêm món")
    print("3. Xem giỏ hàng")
    print("4. Thanh toán")
    print("5. Thoát")

    chon = input("Chọn: ")

    if chon == "1":
        xem_menu()

    elif chon == "2":
        them_mon()

    elif chon == "3":
        xem_gio_hang()

    elif chon == "4":
        thanh_toan()

    elif chon == "5":
        logging.info(
            "Cashier logged out. System shutdown."
        )

        print("Tạm biệt")
        break

    else:
        print("Chọn lại!")