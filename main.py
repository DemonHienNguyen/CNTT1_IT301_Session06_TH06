"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # raise NotImplementedError
    prices = make_prices()
    while True:
        show_menu()
        try:
            choose = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue 
        else:
            match choose:
                case 1:
                    price = input("Giá đóng cửa (đồng): ")
                    try:
                        result = add_price(prices, price)
                    except ValueError as error:
                        print(f"Lỗi: {error}")
                    else:
                        print(f"Đã thêm phiên {result}.")
                    # pass
                case 2:
                    try:
                        k_to_choose = int(input("Số phiên: "))
                    except ValueError:
                        print("Lỗi: Số phiên phải là số nguyên dương.")
                        continue
                    if k_to_choose <= 0:
                        print("Lỗi: Số phiên phải là số nguyên dương.")
                        continue 
                    result = recent_average(prices, k_to_choose)
                    if result[1] is None:
                        print("Không có dữ liệu để tính trung bình.")
                        continue
                    print(", ".join(map(money, result[0])))
                    print(f"Trung bình {len(result[0])} phiên: {money(result[1])}")
                    # pass 
                case 3:
                    result = best_trade(prices)
                    if result is None:
                        print("Không có phiên phù hợp để mua bán")
                        continue 
                    print(f"Mua phiên {result[0]}, bán phiên {result[1]}: lãi {money(result[2])} mỗi cổ phiếu.")
                    # pass 
                case 4:
                    rows = benchmark(SIZES)
                    print("n | best_trade (ms) | getsizeof list giá (byte)")
                    for r in rows:
                        print(f"{rows[0]} | {rows[1]:.2f} | {rows[2]}")
                    # pass 
                case 5:
                    print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
                    break 
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
