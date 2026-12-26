"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    # Đổi chuỗi sang số nguyên rồi kiểm tra miền giá hợp lệ
    try:
        price = int(str(text).strip())
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    if price < 1000 or price > 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return price


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = str(name).strip().lower()
    # Duyệt tìm theo tên không phân biệt hoa thường
    for i in range(len(items)):
        if items[i][0].strip().lower() == target:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = str(name).strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError("Sản phẩm đã có: " + clean_name)
    price = check_price(price_text)
    # Lưu dạng tuple (tên, giá) giống dữ liệu mẫu
    items.append((clean_name, price))
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = str(name).strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    idx = find_index(items, clean_name)
    if idx == -1:
        raise ValueError("Không có sản phẩm " + clean_name)
    new_price = check_price(price_text)
    old_name, old_price = items[idx]
    # Tạo tuple mới thay vào vị trí cũ vì tuple không sửa trực tiếp được
    items[idx] = (old_name, new_price)
    return (old_name, old_price, new_price)


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    # Ưu tiên giá thấp hơn; cùng giá thì so tên không phân biệt hoa thường
    if x[1] != y[1]:
        return x[1] < y[1]
    return x[0].lower() <= y[0].lower()


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    # Trường hợp cơ sở: 0 hoặc 1 phần tử, luôn trả về bản sao mới
    if len(items) <= 1:
        return items[:]

    # Chia đôi danh sách tại len // 2 và gọi đệ quy xếp hai nửa
    mid = len(items) // 2
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])

    # Trộn hai nửa đã xếp thành list kết quả mới
    result = []
    append = result.append
    i = 0
    j = 0
    len_left = len(left)
    len_right = len(right)
    while i < len_left and j < len_right:
        left_item = left[i]
        right_item = right[j]
        # So giá trước; cùng giá thì so tên không phân biệt hoa thường
        if left_item[1] < right_item[1] or (left_item[1] == right_item[1] and left_item[0].lower() <= right_item[0].lower()):
            append(left_item)
            i += 1
        else:
            append(right_item)
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    n = len(items)
    error_msg = "Số sản phẩm phải từ 1 đến %d" % n
    try:
        k = int(str(k_text).strip())
    except ValueError:
        raise ValueError(error_msg)
    if k < 1 or k > n:
        raise ValueError(error_msg)
    return merge_sort_items(items)[:k]
