# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

Bảng dữ liệu là list các tuple (tên sản phẩm, giá nguyên tính bằng đồng). Tên được bỏ khoảng trắng hai đầu khi nhập, so sánh không phân biệt hoa thường. Bảng gốc giữ thứ tự ngành hàng gửi.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Không nhập thêm | Bảng xếp giá tăng dần; cùng giá xếp theo tên. Mỗi dòng dạng `1. Sữa tươi 1L - 32000 đ`. | List rỗng không có dòng sản phẩm. Một sản phẩm vẫn trả list mới. Không thay đổi bảng gốc. |
| 2. Thêm sản phẩm | Tên, giá (chuỗi) | Ví dụ: Đã thêm Trứng gà 10 quả. Sản phẩm được thêm cuối bảng gốc. | Lỗi: Tên sản phẩm không được để trống; Lỗi: Sản phẩm đã có: bánh quy; Lỗi: Giá phải là số nguyên từ 1000 đến 5000000. |
| 3. Đổi giá | Tên, giá mới (chuỗi) | Ví dụ: Đã đổi giá Gạo ST25 5kg: 165000 -> 29000. Giữ nguyên tên và vị trí trong bảng gốc. | Lỗi: Không có sản phẩm Bột giặt; tên rỗng hoặc giá sai báo lỗi như chức năng 2. |
| 4. Xem k sản phẩm rẻ nhất | k (chuỗi, chuyển thành số nguyên) | In k dòng sản phẩm rẻ nhất, giá tăng dần và cùng giá theo tên. | k rỗng, chữ, thập phân, nhỏ hơn 1 hoặc lớn hơn n: Lỗi: Số sản phẩm phải từ 1 đến n (n được thay bằng số sản phẩm hiện có). |
| 5. Thoát | Lựa chọn 5 | Đang có 6 sản phẩm. Tạm biệt! (nếu chưa thêm sản phẩm). | Không có. |

Nếu nhập sai lựa chọn menu, in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." rồi hiện lại menu.

Các trường hợp cần chú ý:

- Cùng giá: Bánh quy và Nước mắm 500ml cùng giá 39000 thì Bánh quy đứng trước. Nếu đổi giá Dầu ăn 1L thành 39000 thì thứ tự ba món là Bánh quy, Dầu ăn 1L, Nước mắm 500ml.
- Giá hợp lệ gồm cả hai đầu 1000 và 5000000. Giá 999, 5000001, 12.5, -2000, abc, chuỗi rỗng đều bị từ chối.
- Tên "  BÁNH QUY  " là tên đã có. Khi đổi giá bằng tên "dầu ăn 1l", chương trình vẫn tìm được "Dầu ăn 1L" và giữ cách viết tên ban đầu.
- Thao tác thêm hoặc đổi giá chỉ sửa bảng sau khi đã kiểm tra dữ liệu; nhập sai thì bảng không đổi.
- Xếp list một sản phẩm hoặc rỗng phải trả list mới. Xem bảng và xem k sản phẩm rẻ nhất không sửa bảng gốc.
- Với 50.000 sản phẩm, dùng Merge sort để giảm số phép so sánh. Kiểm tra thực tế trên môi trường chạy bài làm đạt khoảng 0,147 giây (thời gian có thể khác tùy máy), nhỏ hơn 3 giây.

## 2. Luồng chương trình

1. Khởi tạo bảng từ make_items().
2. In menu và đọc lựa chọn.
3. Xử lý theo chức năng:
   - 1: gọi merge_sort_items(items), in kết quả.
   - 2: nhập tên và giá, gọi add_item(). Hàm kiểm tra tên, trùng tên, giá rồi mới thêm.
   - 3: nhập tên và giá mới, gọi update_price(). Hàm tìm vị trí và kiểm tra giá rồi thay tuple tại vị trí đó.
   - 4: nhập k, gọi cheapest(). Kiểm tra k, xếp bảng trên bản mới rồi lấy k phần tử đầu.
   - 5: in số sản phẩm và thoát vòng lặp.
   - Lựa chọn khác: báo lựa chọn không hợp lệ.
4. Nếu hàm nghiệp vụ báo ValueError, main.py in "Lỗi: " kèm nội dung lỗi.
5. Quay lại bước 2 cho đến khi chọn thoát.

Các hàm trong khuyen_mai.py chỉ xử lý và trả kết quả hoặc phát sinh ValueError; việc nhập và in thuộc main.py.

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

### Giải thuật

- B1 (cơ sở): nếu len(items) <= 1, trả items[:] để tạo list mới.
- B2 (chia): tính mid = len(items) // 2.
- B3: gọi đệ quy để xếp nửa trái items[:mid].
- B4: gọi đệ quy để xếp nửa phải items[mid:].
- B5 (trộn): đặt i = j = 0. Khi cả hai nửa còn phần tử, so sánh phần tử tại i và j. Lấy giá nhỏ hơn trước, nếu giá bằng nhau thì lấy tên nhỏ hơn (không phân biệt hoa thường). Nếu cả hai khóa bằng nhau thì lấy bên trái. Tăng chỉ số phía vừa lấy. Khi một nửa hết, nối phần còn lại của nửa kia vào kết quả rồi trả list mới.

### Lưu đồ

```mermaid
flowchart TD
    A[Bắt đầu merge_sort_items] --> B{Số sản phẩm không quá 1?}
    B -- Có --> C[Trả bản sao list]
    B -- Không --> D[Chia tại mid = len // 2]
    D --> E[Đệ quy xếp nửa trái]
    E --> F[Đệ quy xếp nửa phải]
    F --> G[Khởi tạo result, i = 0, j = 0]
    G --> H{Cả hai nửa còn phần tử?}
    H -- Có --> I{Phần tử trái đứng trước hoặc ngang phần tử phải?}
    I -- Có --> J[Thêm phần tử trái, tăng i]
    I -- Không --> K[Thêm phần tử phải, tăng j]
    J --> H
    K --> H
    H -- Không --> L[Nối phần còn lại]
    L --> M[Trả list kết quả]
```

### Chạy tay với dữ liệu mẫu

Ký hiệu tên sản phẩm (giá tính bằng nghìn đồng):

| Ký hiệu | Sản phẩm | Giá |
|---|---|---:|
| S | Sữa tươi 1L | 32 |
| G | Gạo ST25 5kg | 165 |
| N | Nước mắm 500ml | 39 |
| D | Dầu ăn 1L | 52 |
| M | Mì gói thùng | 105 |
| B | Bánh quy | 39 |

Cây chia theo đúng thứ tự bảng gốc và mid = len // 2:

```text
                   [S, G, N, D, M, B]
                   /                \
              [S, G, N]          [D, M, B]
              /       \          /       \
            [S]      [G, N]    [D]      [M, B]
                     /    \             /    \
                   [G]    [N]         [M]    [B]
```

Các lần trộn từ dưới lên (theo trình tự lời gọi đệ quy):

| Lần | Nửa trái đã xếp | Nửa phải đã xếp | Kết quả |
|---|---|---|---|
| 1 | [G] | [N] | [N, G] |
| 2 | [S] | [N, G] | [S, N, G] |
| 3 | [M] | [B] | [B, M] |
| 4 | [D] | [B, M] | [B, D, M] |
| 5 | [S, N, G] | [B, D, M] | [S, B, N, D, M, G] |

Lần trộn cuối: S được lấy trước vì giá 32 nhỏ hơn 39. B và N cùng giá 39 nên lấy B trước N. Tiếp theo lấy N, D, M rồi nối G còn lại.

Kết quả cuối:

1. Sữa tươi 1L - 32000 đ
2. Bánh quy - 39000 đ
3. Nước mắm 500ml - 39000 đ
4. Dầu ăn 1L - 52000 đ
5. Mì gói thùng - 105000 đ
6. Gạo ST25 5kg - 165000 đ

Thứ tự bảng ban đầu [S, G, N, D, M, B] vẫn được giữ nguyên.

## 4. Ba câu hỏi kiểm tra đệ quy

1. Trường hợp cơ sở là gì? Khi list có 0 hoặc 1 phần tử, đã có thứ tự nên trả bản sao bằng items[:].
2. Bài toán nhỏ hơn là gì và có tiến về cơ sở không? Chia tại len(items) // 2 rồi xếp hai nửa. Khi n >= 2, cả hai nửa đều ngắn hơn n và có ít nhất một phần tử. Chia tiếp sẽ tới cơ sở.
3. Dùng kết quả bài toán con như thế nào? Hai nửa trả về đã xếp đúng quy tắc. Trộn chúng để tạo list xếp đúng của bài toán ban đầu.

Nếu cơ sở chỉ viết len(items) == 1 thì trường hợp list rỗng không dừng. mid = 0, nửa trái vẫn rỗng và hàm tiếp tục gọi lại chính nó trên list rỗng, cuối cùng báo RecursionError. Vì vậy phải dùng len(items) <= 1.

## 5. Big-O và so sánh với Selection sort

Với n sản phẩm:

- Mỗi lần trộn hai nửa có tổng n phần tử cần O(n) thời gian.
- Cây chia có khoảng log2(n) tầng, tổng số phần tử cần xử lý ở mỗi tầng là O(n). Do đó Merge sort có thời gian O(n log n), kể cả dữ liệu gần xếp xong.
- Bộ nhớ phụ O(n) cho các list cắt và list trộn tồn tại đồng thời. Ngăn xếp lời gọi đệ quy có độ sâu O(log n). Tổng bộ nhớ phụ cực đại vẫn là O(n).
- Selection sort có thời gian O(n²) do ở mỗi lượt phải tìm phần tử nhỏ nhất ở đoạn chưa xếp. Nếu xếp tại chỗ thì bộ nhớ phụ O(1), nhưng để không đổi bảng gốc cần thêm bản sao O(n).

Với n = 50.000:

- Selection sort so sánh 50000 × 49999 / 2 = 1.249.975.000 lần.
- Merge sort có tối đa 16 tầng trộn, mỗi tầng không quá 50.000 phép so sánh, tức không quá khoảng 800.000 phép so sánh (thực tế ít hơn).
- Vì chênh lệch số phép so sánh rất lớn nên Merge sort phù hợp hơn với đợt khuyến mãi lớn.

Đã chạy python kiem_tra.py: đạt 4/4 mục, bao gồm kiểm tra 50.000 sản phẩm và chạy menu tự động.
