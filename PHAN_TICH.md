# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | Lựa chọn menu phụ (`str`: `"1"`, `"2"`, `"3"`); với cách `2` và `3` nhập thêm số hành khách `k` (`str` đổi sang `int > 0`) | - Cách `1`: danh sách toàn bộ hành khách theo dạng `<stt>. <mã> \| <họ tên> \| <kg> kg`, kèm dòng `Tổng: <n> hành khách`.<br>- Cách `2`: `k` hành khách đầu tiên (nếu `k > n` thì in tất cả).<br>- Cách `3`: `k` hành khách cuối cùng giữ nguyên thứ tự (nếu `k > n` thì in tất cả). | - `k` không phải số nguyên dương (`0`, số âm, số thực, chữ, rỗng): `Lỗi: Số hành khách phải là số nguyên dương`.<br>- Lựa chọn menu phụ ngoài `1, 2, 3`: `Lựa chọn không hợp lệ.` |
| 2 | Mã đặt chỗ (`str`, 2 chữ cái + 3 chữ số, không phân biệt hoa/thường), họ tên (`str`, không trống), hành lý ký gửi (`str` đổi sang `int` trong `[0, 40]`) | Chèn hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã (bao gồm cả đầu và cuối danh sách) và in `Đã check-in <MÃ> ở vị trí <i>/<n>.` | Danh sách giữ nguyên và in:<br>- Sai định dạng mã: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`<br>- Mã đã tồn tại: `Lỗi: Mã đặt chỗ <MÃ> đã check-in`<br>- Họ tên trống/chỉ có khoảng trắng: `Lỗi: Họ tên không được để trống`<br>- Hành lý không phải số nguyên từ 0 đến 40: `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg` |
| 3 (2 cách tìm) | Lựa chọn menu phụ (`str`: `"1"` tìm tuần tự, `"2"` tìm có dừng sớm); mã đặt chỗ (`str`) | - Tìm thấy: `<Tên cách tìm>: <MÃ> \| <họ tên> \| <kg> kg (so sánh <số> mã).`<br>- Không thấy: `<Tên cách tìm>: không có <MÃ> (so sánh <số> mã).` | - Lựa chọn menu phụ ngoài `1, 2`: `Lựa chọn không hợp lệ.`<br>- Mã đặt chỗ sai định dạng: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số` |
| 4 | Không có dữ liệu nhập | `Tổng hành lý: <tổng> kg. Vượt 20 kg: <số người> hành khách.` (nếu danh sách rỗng: `0 kg` và `0 hành khách`) | Không có lỗi nhập liệu. |
| Menu chính, menu phụ | Lựa chọn menu chính (`str`: `"1"` đến `"5"`), lựa chọn menu phụ (`str`) | - `1..4`: gọi chức năng tương ứng rồi quay lại menu chính.<br>- `5`: in `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` và kết thúc chương trình. | - Menu chính nhập ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>- Menu phụ nhập sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

```text
1. Khởi tạo danh sách passengers = make_passengers() (bản sao 6 hành khách mẫu đã xếp tăng dần theo mã).
2. Lặp vô hạn:
   a. Gọi show_menu() để in menu chính (1..5).
   b. Đọc lựa chọn choice và bỏ khoảng trắng hai đầu.
   c. Nếu choice == "1" (Xem danh sách):
      - In menu phụ (1. Toàn bộ, 2. k người đầu, 3. k người cuối) và đọc sub_choice.
      - Nếu "1": in toàn bộ danh sách kèm "Tổng: <n> hành khách".
      - Nếu "2" hoặc "3": đọc k -> gọi parse_count(k) (nếu lỗi in "Lỗi: ..." và quay lại menu chính) -> gọi first_k/last_k và in.
      - Khác: in "Lựa chọn không hợp lệ.".
   d. Nếu choice == "2" (Check-in):
      - Đọc lần lượt mã đặt chỗ, họ tên, hành lý (kg).
      - Gọi check_in(passengers, code_text, name, kg_text):
        + Chuẩn hóa và kiểm tra định dạng mã (normalize_code).
        + Duyệt danh sách: báo lỗi nếu trùng mã; đồng thời xác định vị trí chèn đầu tiên có mã lớn hơn mã mới.
        + Kiểm tra họ tên khác rỗng và hành lý là số nguyên thuộc [0, 40].
        + Nếu mọi điều kiện hợp lệ mới chèn vào đúng vị trí và trả về vị trí (đếm từ 1).
      - Nếu hợp lệ: in "Đã check-in <MÃ> ở vị trí <i>/<n>.".
      - Nếu có ValueError: in "Lỗi: <thông báo>", danh sách giữ nguyên.
   e. Nếu choice == "3" (Tra cứu mã):
      - In menu phụ (1. Tìm tuần tự, 2. Tìm có dừng sớm) và đọc sub_choice.
      - Nếu ngoài "1", "2": in "Lựa chọn không hợp lệ." và quay lại menu chính.
      - Đọc mã đặt chỗ -> gọi normalize_code (nếu lỗi in "Lỗi: ..." và quay lại menu chính).
      - Gọi find_linear hoặc find_early_stop -> nhận (passenger, comparisons) và in kết quả kèm số lần so sánh.
   f. Nếu choice == "4" (Thống kê hành lý):
      - Gọi baggage_stats(passengers) -> nhận (total_kg, over_limit_count) và in kết quả.
   g. Nếu choice == "5" (Thoát):
      - In "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!" và thoát vòng lặp.
   h. Khác:
      - In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".
```

## 3. Số lần so sánh của hai cách tìm

Với 6 hành khách mẫu đã xếp tăng dần: `AB123`, `BK207`, `CK310`, `DN452`, `HV518`, `QT609`.

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 (tìm thấy ở vị trí thứ 4) | 4 (tìm thấy ở vị trí thứ 4) |
| CA000 | 6 (không có, phải duyệt hết danh sách) | 3 (không có, dừng ngay khi gặp `CK310 > CA000`) |
| AA000 | 6 (không có, phải duyệt hết danh sách) | 1 (không có, dừng ngay ở phần tử đầu `AB123 > AA000`) |
| ZZ999 | 6 (không có, duyệt hết danh sách) | 6 (không có, lớn hơn mọi mã nên vẫn phải duyệt đến cuối) |

**Nhận xét và Big-O:**

- **Khi nào dừng sớm có lợi:** Khi mã cần tìm **không có trong danh sách** và nhỏ hơn một mã nằm sớm trong danh sách (ví dụ `AA000` tiết kiệm 5 lần so sánh, `CA000` tiết kiệm 3 lần so sánh). Với danh sách lớn (ví dụ `n = 600`), tìm mã vắng mặt nằm gần đầu danh sách có thể dừng chỉ sau vài bước thay vì duyệt đủ 600 phần tử.
- **Khi nào dừng sớm không có lợi:**
  - Khi mã **có trong danh sách** (như `DN452`): cả hai cách đều dừng ngay khi gặp phần tử khớp nên số lần so sánh bằng nhau.
  - Khi mã **không có trong danh sách nhưng lớn hơn tất cả các mã hiện có** (như `ZZ999`): điều kiện `current_code > target_code` không bao giờ xảy ra trước cuối danh sách, nên cả hai cách đều phải duyệt đủ `n` phần tử (và cách dừng sớm còn tốn thêm phép so sánh `>` ở mỗi bước).
- **Độ phức tạp Big-O trường hợp xấu nhất:**
  - Tìm tuần tự (`find_linear`): **O(n)** (duyệt qua toàn bộ `n` phần tử khi phần tử ở cuối hoặc không tồn tại).
  - Tìm có dừng sớm (`find_early_stop`): **O(n)** (trường hợp xấu nhất xảy ra khi mã ở cuối danh sách hoặc lớn hơn mọi mã trong danh sách, phải xét đủ `n` phần tử). Dù vậy, hệ số thực tế trong trường hợp không tìm thấy trung bình giảm khoảng một nửa (~`n/2`).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

### Chi phí check-in giữ thứ tự theo `n`

Thao tác `check_in` trên `list` Python gồm hai phần:

1. **Tìm vị trí chèn và kiểm tra trùng mã:** duyệt tuyến tính danh sách có `n` phần tử, tốn tối đa `n` bước so sánh — độ phức tạp **O(n)**.
2. **Chèn phần tử vào vị trí `insert_index` (`passengers.insert(insert_index, ...)`):** Python `list` là mảng động liên tiếp trong bộ nhớ nên phải dịch chuyển toàn bộ `n - insert_index` phần tử phía sau sang phải 1 vị trí:
   - Trường hợp chèn ở **đầu danh sách** (mã nhỏ hơn mọi mã, như `AA001`): tìm vị trí chỉ tốn 1 bước so sánh (nếu dừng sớm khi kiểm tra), nhưng dịch chuyển tới `n` phần tử → **O(n)**.
   - Trường hợp chèn ở **giữa danh sách** (như `CM211`): duyệt khoảng `n/2` phần tử và dịch chuyển khoảng `n/2` phần tử → **O(n)**.
   - Trường hợp chèn ở **cuối danh sách** (mã lớn hơn mọi mã, như `ZZ999`): phải duyệt đủ `n` phần tử để kiểm tra trùng và tìm vị trí cuối, còn bước dịch chuyển là `0` phần tử → vẫn là **O(n)**.

Tổng chi phí cho mỗi lần check-in giữ thứ tự là **O(n)** bước.

### Vì sao chức năng 4 (`baggage_stats`) chỉ cần bộ nhớ phụ O(1)?

Hàm `baggage_stats(passengers)` duyệt qua từng hành khách bằng một vòng `for` và chỉ duy trì **một số lượng hằng số các biến đơn** (`total_kg`, `over_limit_count`, biến lặp `passenger` và `baggage_kg`). Hàm **không tạo thêm list phụ, không dùng list comprehension hay sao chép danh sách** (chẳng hạn không tạo list `[p for p in passengers if p[2] > 20]` hay list các số kg). Do đó, dù danh sách có 6 hay 1.000.000 hành khách, dung lượng bộ nhớ phụ cấp phát thêm luôn không đổi, tức là **O(1)**.
