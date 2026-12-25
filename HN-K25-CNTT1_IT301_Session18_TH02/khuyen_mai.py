"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    try:
        price = int(str(text).strip())
    except (ValueError, TypeError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    if not 1000 <= price <= 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return price


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    name = name.strip().casefold()
    for i, (item_name, price) in enumerate(items):
        if item_name.strip().casefold() == name:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, name) != -1:
        raise ValueError("Sản phẩm đã có: " + name)
    price = check_price(price_text)
    items.append((name, price))
    return name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    index = find_index(items, name)
    if index == -1:
        raise ValueError("Không có sản phẩm " + name)
    new_price = check_price(price_text)
    item_name, old_price = items[index]
    items[index] = (item_name, new_price)
    return item_name, old_price, new_price


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    # Ưu tiên giá; nếu bằng giá thì so tên không phân biệt hoa thường.
    if x[1] != y[1]:
        return x[1] < y[1]
    return x[0].strip().casefold() <= y[0].strip().casefold()


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    # Trường hợp cơ sở luôn trả một list mới.
    if len(items) <= 1:
        return items[:]

    mid = len(items) // 2
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])

    # Trộn hai nửa đã xếp vào list kết quả.
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    message = "Số sản phẩm phải từ 1 đến %d" % len(items)
    try:
        k = int(str(k_text).strip())
    except (ValueError, TypeError):
        raise ValueError(message)
    if not 1 <= k <= len(items):
        raise ValueError(message)
    return merge_sort_items(items)[:k]
