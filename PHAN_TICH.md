# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Kiểm tra mã vận đơn (2 mục con) | `sub_choice` (`"1"` hoặc `"2"`);<br>- Mục `1`: `code_input` (`str`)<br>- Mục `2`: `body_input` (`str` 9 chữ số) | - Mục `1`: `Mã <MÃ> hợp lệ.` hoặc `Mã <MÃ> sai chữ số kiểm tra.`<br>- Mục `2`: `Mã đầy đủ: JT<10 chữ số>` | - Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>- Không đủ/thừa 9 chữ số ở mục `2`: `Lỗi: Cần đúng 9 chữ số`<br>- Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2. Nhận đơn | `code_input` (`str`), `name_input` (`str`) | Thêm vào cuối danh sách `parcels` và in `Đã nhận <MÃ> cho <Người nhận>. Có <n> đơn.` | Danh sách giữ nguyên, in:<br>- `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>- `Lỗi: Mã vận đơn sai chữ số kiểm tra`<br>- `Lỗi: Mã <MÃ> đã được nhận`<br>- `Lỗi: Người nhận không được để trống` |
| 3. Kiểm tra lô mã đối tác | `batch_input` (`str` chứa các mã ngăn cách bởi dấu `,`) | `Hợp lệ <a>/<n> mã.`; nếu có mã sai thì in thêm dòng `Mã sai: <mã 1>, <mã 2>, ...` (giữ nguyên chuỗi người dùng gõ đã `strip` hai đầu, giữ thứ tự) | - Lô toàn mã hợp lệ hoặc lô rỗng: không in dòng `Mã sai` |
| 4. Xem đơn đã nhận | Không nhập thêm | Mỗi dòng `<STT>. <Mã> \| <Người nhận>` | Nếu chưa có đơn nào: `Chưa nhận đơn nào.` |
| Menu chính, menu phụ | Menu chính `choice` (`str` `1..5`), menu phụ `sub_choice` (`str`) | Chạy chức năng tương ứng; chọn `5` in `Đã đóng ca nhận hàng. Tạm biệt!` và kết thúc | Menu phụ sai: `Lựa chọn không hợp lệ.`<br>Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```plaintext
BƯỚC 1: Khởi tạo parcels = make_parcels() (3 đơn mẫu đã nhận).
BƯỚC 2: Vòng lặp chính (while True):
    2.1. In menu chính 1..5 và đọc choice.
    2.2. Xử lý theo choice:
        - choice == "1":
            + Hỏi mục phụ ("1": kiểm tra một mã, "2": tính chữ số kiểm tra).
            + Nếu "1": đọc mã -> normalize() -> is_valid() -> in hợp lệ hoặc sai chữ số kiểm tra.
            + Nếu "2": đọc 9 chữ số đầu -> check_digit() -> in "Mã đầy đủ: JT...".
            + Khác: in "Lựa chọn không hợp lệ."
        - choice == "2":
            + Đọc mã vận đơn và tên người nhận -> gọi receive(parcels, code, name).
            + Nếu hợp lệ in xác nhận đã nhận; nếu ValueError in "Lỗi: <thông báo>".
        - choice == "3":
            + Đọc dòng lô mã, tách theo dấu "," -> gọi đệ quy invalid_codes(raw_codes).
            + In "Hợp lệ <a>/<n> mã." và nếu danh sách mã sai khác rỗng thì in "Mã sai: ...".
        - choice == "4":
            + In tuần tự (bằng đệ quy) các đơn trong parcels.
        - choice == "5":
            + In "Đã đóng ca nhận hàng. Tạm biệt!" rồi break.
        - Khác:
            + In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean(text)` | `text == ""` $\rightarrow$ trả về `""` | Nếu `text[0]` là `' '` hoặc `'-'` thì trả `clean(text[1:])`; ngược lại trả `text[0].upper() + clean(text[1:])` | Mỗi lời gọi cắt bỏ đúng 1 ký tự đầu (`text[1:]`), độ dài chuỗi giảm đi `1` nên sau `len(text)` bước chắc chắn về `""`. |
| `luhn_sum(digits, double)` | `digits == ""` $\rightarrow$ trả về `0` | Xét chữ số cuối `d = int(digits[-1])` (nếu `double` là `True` thì nhân 2, lớn hơn 9 thì trừ 9), cộng với `luhn_sum(digits[:-1], not double)` | Mỗi bước cắt bỏ chữ số cuối (`digits[:-1]`), độ dài giảm đi `1` nên sau `len(digits)` tầng chắc chắn chạm `""`. |
| `invalid_codes(codes)` | `codes == []` $\rightarrow$ trả về `[]` | Kiểm tra `raw = codes[0].strip()` bằng `normalize` và `is_valid`; gọi `rest = invalid_codes(codes[1:])`, trả `rest` nếu hợp lệ hoặc `[raw] + rest` nếu sai | Mỗi lần gọi truyền `codes[1:]` làm số lượng mã giảm đi `1`, sau `len(codes)` bước chắc chắn gặp `[]`. |

**Chạy tay `luhn_sum("8402193752", False)` (từ phải sang trái):**

| Tầng | Chữ số (`digits[-1]`) | Gấp đôi? (`double`) | Giá trị cộng |
|---|---|---|---|
| 1 | `'2'` | `False` | `2` |
| 2 | `'5'` | `True` | `5 × 2 = 10 -> 10 - 9 = 1` |
| 3 | `'7'` | `False` | `7` |
| 4 | `'3'` | `True` | `3 × 2 = 6` |
| 5 | `'9'` | `False` | `9` |
| 6 | `'1'` | `True` | `1 × 2 = 2` |
| 7 | `'2'` | `False` | `2` |
| 8 | `'0'` | `True` | `0 × 2 = 0` |
| 9 | `'4'` | `False` | `4` |
| 10 | `'8'` | `True` | `8 × 2 = 16 -> 16 - 9 = 7` |
| 11 *(cơ sở)* | `""` | `False` | `0` |

**Tổng cộng:** `2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 + 0 = 40` (chia hết cho `10` $\rightarrow$ mã `JT8402193752` hợp lệ).

## 4. Chi phí chép chuỗi khi cắt text[1:]

- Trong Python, kiểu `str` là **bất biến (immutable)**, nên mỗi lần gọi `text[1:]` trên chuỗi dài $k$ phải cấp phát và sao chép $k - 1$ ký tự sang chuỗi mới (ngoài ra phép nối `first_char.upper() + ...` khi quay lui cũng sao chép tối đa $k$ ký tự).
- Tính riêng cho thao tác cắt `text[1:]` với chuỗi ban đầu dài $n$ ký tự:
  $$(n - 1) + (n - 2) + \dots + 1 + 0 = \frac{n(n - 1)}{2} \text{ ký tự}$$
- **Độ phức tạp thời gian theo $n$:** **$O(n^2)$** (tuy nhiên với mã vận đơn thực tế chỉ dài khoảng `12–20` ký tự thì $\frac{20 \times 19}{2} = 190$ ký tự là không đáng kể).
