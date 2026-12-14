"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print(f"Công thức: {shop.formula}")
            for code, name, price, promo in promo_prices(shop):
                print(f"{code} | {name} | {money(price)} -> {money(promo)}")
        elif choice == "2":
            text = input("Công thức: ")
            try:
                applied = set_formula(shop, text)
                print(f"Đã áp dụng: {applied}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            sub_choice = input("Chọn giải pháp (1 hoặc 2): ").strip()
            if sub_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            text = input("Công thức: ")
            raw_price = input("Giá gốc: ").strip()
            if not raw_price.isdigit():
                print("Lỗi: Giá gốc không hợp lệ")
                continue
            price = int(raw_price)
            try:
                res = eval_v1(text, price) if sub_choice == "1" else eval_v2(text, price)
                print(f"Kết quả: {money(res)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms1, ms2 in benchmark(SIZES):
                print(f"{n} | {ms1} | {ms2}")
        elif choice == "5":
            print("Đã lưu công thức. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
