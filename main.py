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
    # Khởi tạo 6 sản phẩm mẫu theo thứ tự ngành hàng gửi lên
    items = make_items()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if choice == "1":
            # Hiển thị bảng giá đã xếp bằng Merge sort trên list mới, giữ nguyên bảng gốc
            show_rows(merge_sort_items(items))
        elif choice == "2":
            # Nhập tên và giá rồi gọi add_item để kiểm tra và thêm vào cuối danh sách
            try:
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (đồng): ")
            except (EOFError, KeyboardInterrupt):
                break
            try:
                added_name = add_item(items, name, price_text)
                print("Đã thêm %s" % added_name)
            except ValueError as err:
                print("Lỗi: %s" % err)
        elif choice == "3":
            # Nhập tên và giá mới để cập nhật giá sản phẩm đã có
            try:
                name = input("Tên sản phẩm: ")
                price_text = input("Giá mới (đồng): ")
            except (EOFError, KeyboardInterrupt):
                break
            try:
                item_name, old_price, new_price = update_price(items, name, price_text)
                print("Đã đổi giá %s: %d -> %d" % (item_name, old_price, new_price))
            except ValueError as err:
                print("Lỗi: %s" % err)
        elif choice == "4":
            # Xem k sản phẩm có giá thấp nhất
            try:
                k_text = input("Số sản phẩm muốn xem: ")
            except (EOFError, KeyboardInterrupt):
                break
            try:
                rows = cheapest(items, k_text)
                show_rows(rows)
            except ValueError as err:
                print("Lỗi: %s" % err)
        elif choice == "5":
            # In tổng số sản phẩm hiện có rồi thoát vòng lặp
            print("Đang có %d sản phẩm. Tạm biệt!" % len(items))
            break
        else:
            # Báo lỗi khi chọn ngoài 1-5 và hiện lại menu
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
