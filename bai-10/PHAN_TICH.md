# Phân tích và thiết kế: thứ tự lấy hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `priority_rank(label)` | Chuỗi nhãn mức ưu tiên | Số nguyên `0` (Hỏa tốc), `1` (Nhanh), `2` (Tiêu chuẩn), bỏ khoảng trắng đầu/cuối và không phân biệt hoa thường | `-1` với nhãn khác, chuỗi rỗng hoặc giá trị không phải chuỗi |
| `time_to_minutes(text)` | Chuỗi giờ `HH:MM` | Số phút từ 0 giờ; ví dụ `08:05` → `485` | `-1` nếu sai định dạng, không đủ hai chữ số, ký tự không phải số, giờ ngoài `00`–`23` hoặc phút ngoài `00`–`59` |
| `dispatch_order(orders)` | List các tuple `(mã, mức ưu tiên, giờ)` | List các dòng chuỗi của đơn hợp lệ đã sắp theo ưu tiên, giờ tăng dần, mã tăng dần; in nhãn ưu tiên chuẩn | Đơn sai mức ưu tiên bị bỏ qua trước khi kiểm tra giờ; đơn có giờ sai bị bỏ qua; các thông báo bỏ qua giữ thứ tự nhận. List rỗng trả `["Không có đơn"]`. Không thay đổi list đầu vào. |

## 2. Dữ liệu dùng để so sánh hai đơn

Đổi mỗi đơn hợp lệ thành một bản ghi có khóa `(hạng ưu tiên, phút, mã)`. So sánh khóa tuple theo thứ tự từ trái sang phải trong một phép so sánh: hạng nhỏ hơn đứng trước; nếu bằng nhau thì phút nhỏ hơn đứng trước; nếu vẫn bằng thì mã nhỏ hơn theo thứ tự chuỗi đứng trước. Bản ghi còn lưu nhãn chuẩn và chuỗi giờ để tạo dòng kết quả.

Mã giả:

```text
với mỗi (mã, nhãn, giờ):
    hạng = priority_rank(nhãn)
    nếu hạng không hợp lệ: ghi thông báo bỏ qua; tiếp tục
    phút = time_to_minutes(giờ)
    nếu giờ không hợp lệ: ghi thông báo bỏ qua; tiếp tục
    thêm ((hạng, phút, mã), nhãn chuẩn, giờ) vào danh sách hợp lệ

dùng Insertion sort để sắp danh sách hợp lệ theo khóa tuple
tạo dòng kết quả từ danh sách hợp lệ, rồi nối các thông báo bỏ qua
```

## 3. Chọn thuật toán

| Thuật toán | Số phép so sánh ước lượng (Bẫy 5) | Nhận xét |
|---|---|---|
| Selection sort | `n(n-1)/2` = `5.003 × 5.002 / 2` = **12.512.503** | Số so sánh luôn bậc hai, kể cả khi 5.000 đơn đầu đã đúng thứ tự. |
| Bubble sort có cờ dừng sớm | **Xấp xỉ 12,5 triệu** | Ba đơn nhỏ ở cuối chỉ dịch trái khoảng một vị trí mỗi lượt. Phải qua khoảng 5.000 lượt có hoán đổi; cờ chỉ dừng khi có cả một lượt không hoán đổi, nên không giúp nhiều ở dữ liệu này. |
| Insertion sort | **Khoảng 20.000** | 5.000 đơn đã đúng thứ tự cần 4.999 so sánh. Mỗi đơn Hỏa tốc mới ở cuối phải đi qua khoảng 5.000 đơn Tiêu chuẩn (thêm tối đa vài so sánh giữa ba đơn mới), tổng khoảng 20.000–20.002. Đây là lựa chọn phù hợp với danh sách gần đúng thứ tự. |

Insertion sort tận dụng được đoạn dữ liệu đã có thứ tự: khi chèn từng phần tử mới, chỉ các phần tử đứng sau vị trí chèn mới cần dịch. Không dùng `sort()` hoặc `sorted()`.

## 4. Giải thuật từng bước và lưu đồ

1. Nếu đầu vào rỗng, trả `["Không có đơn"]`.
2. Duyệt đơn theo thứ tự nhận. Kiểm tra hạng ưu tiên trước; nếu sai, ghi thông báo tương ứng và chuyển sang đơn tiếp theo.
3. Với mức ưu tiên hợp lệ, kiểm tra giờ. Nếu sai, ghi thông báo giờ và chuyển tiếp.
4. Chuyển đơn hợp lệ thành khóa `(hạng, phút, mã)`, kèm nhãn chuẩn và giờ gốc.
5. Dùng Insertion sort để chèn từng bản ghi vào đúng vị trí trong danh sách hợp lệ.
6. Định dạng các đơn hợp lệ thành dòng; nối các thông báo bỏ qua (đã giữ đúng thứ tự nhận) rồi trả về.

Lưu đồ dạng văn bản:

```text
Bắt đầu
  ↓
orders rỗng? ── Có ──→ trả ["Không có đơn"] → Kết thúc
  │ Không
  ↓
Lặp từng đơn → mức ưu tiên hợp lệ?
                  ├─ Không → ghi lỗi mức ưu tiên → đơn kế tiếp
                  └─ Có → giờ hợp lệ?
                              ├─ Không → ghi lỗi giờ → đơn kế tiếp
                              └─ Có → tạo khóa và thêm bản ghi hợp lệ
  ↓ hết đơn
Insertion sort các bản ghi hợp lệ theo khóa
  ↓
Định dạng đơn hợp lệ + nối lỗi theo thứ tự nhận
  ↓
Kết thúc
```

## 5. Chạy tay kịch bản

Các đơn hợp lệ ban đầu theo thứ tự nhận là `LZ1001, LZ1002, LZ1003, LZ1004, LZ1006, LZ0999`; `LZ1005` và `LZ1007` được ghi vào danh sách bỏ qua. Các lượt chèn của Insertion sort:

| Lượt | Danh sách đơn hợp lệ sau khi chèn |
|---|---|
| Bắt đầu | `LZ1001` |
| Chèn `LZ1002` | `LZ1002, LZ1001` |
| Chèn `LZ1003` | `LZ1003, LZ1002, LZ1001` |
| Chèn `LZ1004` | `LZ1003, LZ1004, LZ1002, LZ1001` |
| Chèn `LZ1006` | `LZ1003, LZ1006, LZ1004, LZ1002, LZ1001` |
| Chèn `LZ0999` | `LZ0999, LZ1003, LZ1006, LZ1004, LZ1002, LZ1001` |

`LZ1003`, `LZ1006`, `LZ0999` cùng mức và giờ nên thứ tự cuối cùng được quyết định bằng mã tăng dần.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[]` | `["Không có đơn"]` | `["Không có đơn"]` |
| `[("A", " hỏa tốc ", "09:00"), ("B", "NHANH", "08:00"), ("C", " tiêu chuẩn ", "07:00")]` | `["A \| Hỏa tốc \| 09:00", "B \| Nhanh \| 08:00", "C \| Tiêu chuẩn \| 07:00"]` | Trùng kết quả mong đợi; nhãn in chuẩn. |
| `[("A", "Siêu tốc", "25:10"), ("B", "Nhanh", "25:10"), ("C", "Nhanh", "8:05"), ("D", "Nhanh", "07:60"), ("E", "Nhanh", "ab:cd")]` | Bỏ qua A vì mức ưu tiên; bỏ qua B–E vì giờ; thứ tự thông báo A, B, C, D, E. | Trùng kết quả mong đợi; mức ưu tiên sai được báo trước giờ sai. |
| `[("LZ1006", "Hỏa tốc", "08:40"), ("LZ0999", "hỏa tốc", "08:40"), ("LZ1003", "Hỏa tốc", "08:40")]` | `["LZ0999 \| Hỏa tốc \| 08:40", "LZ1003 \| Hỏa tốc \| 08:40", "LZ1006 \| Hỏa tốc \| 08:40"]` | Trùng kết quả mong đợi. |
| `[("LZ8", "Tiêu chuẩn", "08:05"), ("LZ9", "Nhanh", "25:10")]` | `["LZ8 \| Tiêu chuẩn \| 08:05", "Bỏ qua LZ9: giờ '25:10' không hợp lệ"]`; list nguồn giữ nguyên. | Trùng kết quả mong đợi; list nguồn không bị thay đổi. |
| 5.000 đơn Tiêu chuẩn đã xếp + 3 đơn Hỏa tốc ở cuối (`n = 5.003`) | 5.003 dòng; ba mã Hỏa tốc mới đứng đầu theo thứ tự mã. | 5.003 dòng; ba đơn mới đứng đầu; test thời gian dưới 1 giây đạt. |

Kịch bản mẫu `python dieu_phoi.py` cũng chạy đúng các dòng được yêu cầu: sáu đơn hợp lệ theo thứ tự ở mục 5, tiếp theo hai thông báo bỏ qua theo thứ tự nhận, và cuối cùng `['Không có đơn']`.

## 7. Độ phức tạp

Gọi `n` là số đơn đầu vào, `v` là số đơn hợp lệ (`v ≤ n`). Kiểm tra và chuyển đổi đơn tốn `O(n)`; Insertion sort tốn `O(v)` tốt nhất khi danh sách đã đúng thứ tự, và `O(v²)` xấu nhất khi thứ tự ngược. Vì vậy `dispatch_order` có thời gian **tốt nhất `O(n)`**, **xấu nhất `O(n²)`**. Danh sách bản ghi hợp lệ, thông báo lỗi và kết quả cần được giữ riêng để không sửa `orders`, nên bộ nhớ phụ tổng cộng là **`O(n)`**; phần sắp xếp Insertion sort dùng thêm `O(1)` bộ nhớ ngoài danh sách bản ghi đó.
