"""Chương trình menu dòng lệnh đếm bước tìm giá vé Traveloka. Chạy: python main.py"""
from dem_buoc import make_prices, parse_price, linear_steps, binary_steps, parse_sizes, step_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TRAVELOKA - ĐẾM BƯỚC TÌM GIÁ VÉ =====")
    print("1. Xem danh sách giá")
    print("2. Tìm một giá vé")
    print("3. Bảng số bước ở trường hợp xấu nhất")
    print("4. Thoát")


def place(index):
    """Có sẵn. Vị trí in ra cho người dùng: đếm từ 1; -1 thành "không có"."""
    return "không có" if index == -1 else "vị trí %d" % (index + 1)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                print(f"Danh sách giá (nghìn đồng): {prices}")
                print(f"Có {len(prices)} chuyến")

            case "2":
                text = input("Nhập giá vé cần tìm: ")
                try:
                    target = parse_price(text)
                    lin_idx, lin_steps = linear_steps(prices, target)
                    bin_idx, bin_steps = binary_steps(prices, target)
                    print(
                        f"Giá {target}: tuần tự {place(lin_idx)} sau {lin_steps} bước "
                        f"| nhị phân {place(bin_idx)} sau {bin_steps} bước"
                    )
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                text = input("Nhập các kích thước (gấp đôi nhau): ")
                try:
                    sizes = parse_sizes(text)
                    rows = step_table(sizes)
                    for n, lin_steps, bin_steps in rows:
                        print(f"n = {n} | tuần tự {lin_steps} bước | nhị phân {bin_steps} bước")
                    ratio = rows[-1][1] / rows[-2][1]
                    diff = rows[-1][2] - rows[-2][2]
                    print(f"Gấp đôi n: tuần tự tăng {ratio:.2f} lần, nhị phân thêm {diff} bước")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()