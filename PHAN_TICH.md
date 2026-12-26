# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

### Theo từng chức năng CLI

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá (thấp đến cao) | Lựa chọn `"1"` (`str`) | In danh sách xếp tăng dần dạng `1. <tên> - <giá> đ` | Bẫy 1: cùng giá xếp theo tên (`Bánh quy` trước `Nước mắm 500ml` ở mức 39000 đ). Bẫy 3: list 1 phần tử trả list mới. Bẫy 4: list `items` gốc giữ nguyên thứ tự gửi. Bẫy 5: 50.000 sản phẩm xếp xong dưới 3 giây bằng Merge sort đệ quy, không dùng `sort()`/`sorted()`. |
| 2. Thêm sản phẩm | Lựa chọn `"2"`; tên (`str`), giá (`str` đổi sang `int` từ 1000 đến 5000000) | Bỏ khoảng trắng hai đầu tên, thêm `(tên, giá)` vào cuối `items`; in `Đã thêm <tên>` | Tên rỗng/toàn khoảng trắng -> `Lỗi: Tên sản phẩm không được để trống`. Trùng tên không phân biệt hoa thường (`bánh quy`, `BÁNH QUY`) -> `Lỗi: Sản phẩm đã có: <tên>`. Bẫy 2 (giá < 1000, > 5000000, số thập phân, số âm, chữ, rỗng) -> `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` (không đổi bảng). |
| 3. Đổi giá | Lựa chọn `"3"`; tên (`str`), giá mới (`str` đổi sang `int` từ 1000 đến 5000000) | Tìm không phân biệt hoa thường, thay bằng tuple `(tên gốc, giá mới)`; in `Đã đổi giá <tên>: <cũ> -> <mới>` | Tên rỗng -> `Lỗi: Tên sản phẩm không được để trống`. Không có sản phẩm -> `Lỗi: Không có sản phẩm <tên>`. Bẫy 2: giá sai -> `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` (giữ nguyên giá cũ). Bẫy 1: sau khi đổi giá bằng món khác (ví dụ 29000 đ) thì khi xem vẫn xếp theo tên. |
| 4. Xem k sản phẩm rẻ nhất | Lựa chọn `"4"`; số lượng `k` (`str` đổi sang `int`, từ `1` đến `n`) | Lấy `k` phần tử đầu của bản xếp tăng dần và in theo dạng `1. <tên> - <giá> đ` | `k <= 0`, `k > n`, chữ hoặc rỗng -> `Lỗi: Số sản phẩm phải từ 1 đến <n>`. List gốc không đổi, các món cùng giá vẫn theo tên. |
| 5. Thoát | Lựa chọn `"5"` (`str`) | In `Đang có <n> sản phẩm. Tạm biệt!` rồi kết thúc | Phản ánh đúng số sản phẩm hiện có sau các thao tác thêm thành công. |
| Nhập menu sai | Chuỗi khác `"1"`..`"5"` (ví dụ `"9"`, chữ, rỗng) | Không đổi dữ liệu | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu, không dừng chương trình. |

### Input / Output các hàm trong `khuyen_mai.py`

- `check_price(text)`: nhận `text`, đổi sang số nguyên `1000..5000000` -> trả `int`; sai ném `ValueError("Giá phải là số nguyên từ 1000 đến 5000000")`.
- `find_index(items, name)`: tìm vị trí sản phẩm khớp `name` (bỏ khoảng trắng, không phân biệt hoa thường) -> trả chỉ số `int` hoặc `-1`.
- `add_item(items, name, price_text)`: kiểm tra tên rỗng, tên trùng, giá hợp lệ -> thêm `(clean_name, price)` vào `items` và trả `clean_name`; sai ném `ValueError`.
- `update_price(items, name, price_text)`: tìm sản phẩm, kiểm tra giá mới -> thay `items[idx] = (old_name, new_price)` và trả `(old_name, old_price, new_price)`; sai ném `ValueError`.
- `comes_first(x, y)`: nhận hai tuple `(tên, giá)` -> trả `True` nếu `x[1] < y[1]` hoặc `x[1] == y[1]` và `x[0].lower() <= y[0].lower()`.
- `merge_sort_items(items)`: xếp tăng dần bằng Merge sort đệ quy trên list mới, không sửa `items`.
- `cheapest(items, k_text)`: kiểm tra `1 <= k <= len(items)` -> trả `merge_sort_items(items)[:k]`; sai ném `ValueError`.

## 2. Luồng chương trình

Mã giả của `main()`:

```text
items = make_items()
lặp vô hạn:
    show_menu()
    đọc choice = input("Chọn chức năng (1-5): ").strip()

    nếu choice == "1":
        show_rows(merge_sort_items(items))

    ngược lại nếu choice == "2":
        đọc name, price_text từ bàn phím
        thử:
            added_name = add_item(items, name, price_text)
            in "Đã thêm <added_name>"
        bắt ValueError err:
            in "Lỗi: <err>"

    ngược lại nếu choice == "3":
        đọc name, price_text từ bàn phím
        thử:
            item_name, old_price, new_price = update_price(items, name, price_text)
            in "Đã đổi giá <item_name>: <old_price> -> <new_price>"
        bắt ValueError err:
            in "Lỗi: <err>"

    ngược lại nếu choice == "4":
        đọc k_text từ bàn phím
        thử:
            rows = cheapest(items, k_text)
            show_rows(rows)
        bắt ValueError err:
            in "Lỗi: <err>"

    ngược lại nếu choice == "5":
        in "Đang có <len(items)> sản phẩm. Tạm biệt!"
        thoát vòng lặp

    ngược lại:
        in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

### Giải thuật từng bước (`merge_sort_items(items)`)

- B1 (Cơ sở): Nếu `len(items) <= 1` thì trả về bản sao mới `items[:]` và kết thúc.
- B2 (Chia): Tính `mid = len(items) // 2`, tách `items` thành hai nửa `items[:mid]` và `items[mid:]`.
- B3 (Xếp nửa trái): Gọi đệ quy `left = merge_sort_items(items[:mid])`.
- B4 (Xếp nửa phải): Gọi đệ quy `right = merge_sort_items(items[mid:])`.
- B5 (Trộn): Tạo list rỗng `result`, đặt `i = 0`, `j = 0`.
  - Lặp khi `i < len(left)` và `j < len(right)`:
    - Nếu `comes_first(left[i], right[j])` đúng (giá trái nhỏ hơn, hoặc cùng giá mà tên trái `<=` tên phải) thì thêm `left[i]` vào `result`, tăng `i += 1`.
    - Ngược lại thêm `right[j]` vào `result`, tăng `j += 1`.
  - Nối toàn bộ phần còn lại của `left[i:]` và `right[j:]` vào cuối `result`, rồi trả về `result`.

### Lưu đồ

```text
[Bắt đầu merge_sort_items(items)]
        |
        v
< len(items) <= 1 ? > --(Đúng)--> [Trả về items[:]] --> [Kết thúc]
        | (Sai)
        v
[mid = len(items) // 2]
        |
        v
[left = merge_sort_items(items[:mid])]
        |
        v
[right = merge_sort_items(items[mid:])]
        |
        v
[result = []; i = 0; j = 0]
        |
        v
< i < len(left) và j < len(right) ? > --(Sai)--> [Nối left[i:] và right[j:] vào result]
        | (Đúng)                                                 |
        v                                                        v
< comes_first(left[i], right[j]) ? >                      [Trả về result] --> [Kết thúc]
    | (Đúng)                  | (Sai)
    v                         v
[Thêm left[i]; i += 1]    [Thêm right[j]; j += 1]
    |                         |
    +------------+------------+
                 |
                 +--> (quay lại điều kiện while)
```

### Cây chia và các lần trộn trên 6 sản phẩm mẫu

Dữ liệu mẫu từ `make_items()` (viết gọn dạng `Tên(giá nghìn)`):
`[Sữa tươi(32), Gạo ST25(165), Nước mắm(39), Dầu ăn(52), Mì gói(105), Bánh quy(39)]`

Cây chia theo `mid = len // 2`:

```text
[Sữa tươi(32), Gạo ST25(165), Nước mắm(39), Dầu ăn(52), Mì gói(105), Bánh quy(39)]
                     /                                       \
   [Sữa tươi(32), Gạo ST25(165), Nước mắm(39)]    [Dầu ăn(52), Mì gói(105), Bánh quy(39)]
         /                      \                        /                    \
  [Sữa tươi(32)]      [Gạo ST25(165), Nước mắm(39)]  [Dầu ăn(52)]    [Mì gói(105), Bánh quy(39)]
                         /              \                               /            \
                  [Gạo ST25(165)]  [Nước mắm(39)]                 [Mì gói(105)]  [Bánh quy(39)]
```

Các lần trộn:
- Lần trộn 1: `[Gạo ST25(165)]` + `[Nước mắm(39)]` -> `39 < 165` -> `[Nước mắm(39), Gạo ST25(165)]`.
- Lần trộn 2: `[Sữa tươi(32)]` + `[Nước mắm(39), Gạo ST25(165)]` -> `32 < 39` -> `[Sữa tươi(32), Nước mắm(39), Gạo ST25(165)]`.
- Lần trộn 3: `[Mì gói(105)]` + `[Bánh quy(39)]` -> `39 < 105` -> `[Bánh quy(39), Mì gói(105)]`.
- Lần trộn 4: `[Dầu ăn(52)]` + `[Bánh quy(39), Mì gói(105)]` -> lấy `Bánh quy(39)`, rồi `Dầu ăn(52)`, còn lại `Mì gói(105)` -> `[Bánh quy(39), Dầu ăn(52), Mì gói(105)]`.
- Lần trộn 5 (trộn cuối): `[Sữa tươi(32), Nước mắm(39), Gạo ST25(165)]` + `[Bánh quy(39), Dầu ăn(52), Mì gói(105)]`:
  - `Sữa tươi(32)` vs `Bánh quy(39)` -> chọn `Sữa tươi(32)`.
  - `Nước mắm(39)` vs `Bánh quy(39)` -> cùng giá 39000, so tên `"nước mắm 500ml" <= "bánh quy"` sai -> chọn `Bánh quy(39)`.
  - `Nước mắm(39)` vs `Dầu ăn(52)` -> chọn `Nước mắm(39)`.
  - `Gạo ST25(165)` vs `Dầu ăn(52)` -> chọn `Dầu ăn(52)`.
  - `Gạo ST25(165)` vs `Mì gói(105)` -> chọn `Mì gói(105)` (hết nửa phải).
  - Nối phần dư bên trái: `Gạo ST25(165)`.
  - Kết quả cuối: `[Sữa tươi 1L (32000), Bánh quy (39000), Nước mắm 500ml (39000), Dầu ăn 1L (52000), Mì gói thùng (105000), Gạo ST25 5kg (165000)]`.

## 4. Ba câu hỏi kiểm tra đệ quy

Áp dụng 3 câu hỏi kiểm tra đệ quy cho `merge_sort_items(items)`:

1. Trường hợp cơ sở có đúng không?
   - Cơ sở là `len(items) <= 1`: list có 0 phần tử (rỗng) hoặc 1 phần tử mặc nhiên đã xếp đúng thứ tự. Hàm trả về `items[:]` là một list mới (thỏa Bẫy 3: không trả chính tham chiếu list đầu vào).
2. Các lời gọi đệ quy có làm bài toán nhỏ đi và tiến về cơ sở không?
   - Khi đi qua bước cơ sở thì `len(items) >= 2`, nên `mid = len(items) // 2` luôn nằm trong khoảng `1 <= mid <= len(items) - 1`. Cả `items[:mid]` (độ dài `mid`) và `items[mid:]` (độ dài `len(items) - mid`) đều có kích thước lớn hơn 0 và nhỏ hơn hẳn `len(items)`. Sau mỗi bước kích thước giảm gần một nửa nên chắc chắn đạt `<= 1` và dừng.
3. Nếu hai lời gọi đệ quy trả kết quả đúng thì bước trộn có cho kết quả đúng của bài toán lớn không?
   - Khi `left` và `right` đã xếp tăng dần theo `comes_first`, vòng `while` luôn chọn phần tử nhỏ hơn ở đầu hai nửa đưa vào `result`, rồi nối nốt phần dư đã xếp của nửa còn lại. Vì vậy `result` chứa đủ mọi phần tử ban đầu theo đúng thứ tự giá tăng dần (cùng giá theo tên) và không làm đổi `items`.

Nếu cơ sở viết sai thành `len(items) == 1` (thiếu trường hợp `0`):
- Khi gọi `merge_sort_items([])` với danh sách rỗng (`len == 0`), điều kiện `len(items) == 1` là sai.
- Hàm tính `mid = 0 // 2 = 0` rồi lại gọi đệ quy `merge_sort_items(items[:0])`, tức gọi lại chính `merge_sort_items([])` với kích thước không hề giảm.
- Chương trình rơi vào đệ quy vô hạn và dừng đột ngột với lỗi `RecursionError: maximum recursion depth exceeded`.

## 5. Big-O và so sánh với Selection sort

Độ phức tạp của Merge sort (`merge_sort_items`) với `n` sản phẩm:
- Thời gian: `O(n log n)` ở mọi trường hợp (tốt nhất, trung bình, xấu nhất). Mảng bị chia đôi qua khoảng `log2(n)` tầng; ở mỗi tầng, tổng chi phí duyệt và trộn tất cả các mảng con là `O(n)` -> tổng thời gian `O(n log n)`.
- Bộ nhớ phụ: `O(n)` vì phải tạo các lát cắt `items[:mid]`, `items[mid:]` và list `result` mới ở mỗi lần trộn (cộng thêm ngăn xếp đệ quy `O(log n)`, tổng vẫn là `O(n)`).

Vì sao với `n = 50.000` sản phẩm, Merge sort xong nhanh còn Selection sort thì không:
- Merge sort (`O(n log n)`): với `n = 50.000`, `log2(50.000) ≈ 15,6`, nên tổng số phép so sánh chỉ khoảng `50.000 * 15,6 ≈ 780.000` phép (~0,78 triệu phép). Trên Python, Merge sort hoàn thành chỉ trong chưa đầy 1 giây (dưới ngưỡng 3 giây của đề).
- Selection sort (`O(n^2)`): luôn tốn đúng `n(n - 1) / 2 = 50.000 * 49.999 / 2 ≈ 1.250.000.000` phép so sánh (~1,25 tỷ phép), nhiều hơn Merge sort khoảng 1.600 lần. Với tốc độ vòng lặp trong Python, 1,25 tỷ phép so sánh sẽ mất hàng chục giây đến vài phút nên không thể xong trong 3 giây.
