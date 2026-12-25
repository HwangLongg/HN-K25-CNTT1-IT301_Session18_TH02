"""Chương trình menu dòng lệnh bảng giá khuyến mãi Co.opmart. Chạy: python main.py"""
from khuyen_mai import make_items, add_item, update_price, merge_sort_items, cheapest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. Sữa tươi 1L - 32000 đ"."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ" % (k, name, price))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    items = make_items()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_rows(merge_sort_items(items))
            elif choice == "2":
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (đồng): ")
                print("Đã thêm " + add_item(items, name, price_text))
            elif choice == "3":
                name = input("Tên sản phẩm: ")
                price_text = input("Giá mới (đồng): ")
                item_name, old_price, new_price = update_price(items, name, price_text)
                print("Đã đổi giá %s: %d -> %d" % (item_name, old_price, new_price))
            elif choice == "4":
                k_text = input("Số sản phẩm cần xem: ")
                show_rows(cheapest(items, k_text))
            elif choice == "5":
                print("Đang có %d sản phẩm. Tạm biệt!" % len(items))
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            # Dữ liệu sai chỉ báo lỗi và quay lại menu.
            print("Lỗi: " + str(error))
        except EOFError:
            break


if __name__ == "__main__":
    main()
