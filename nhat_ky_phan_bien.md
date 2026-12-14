# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Lê Phước Lộc  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Ghi nhật ký sau `arrive` và khi nhật ký đã đầy (`log_size=3`) | `test_em_note_thu_tu_va_khi_nhat_ky_day` | FAILED (`AssertionError`: thứ tự log bị ngược và đẩy mất dòng mới nhất khi đầy) | **sửa** | Dòng `room.log.appendleft(text)` ghi sai đầu trái $\rightarrow$ sửa thành `room.log.append(text)` để ghi vào bên phải | PASSED |
| `peek_next` | Hàng chờ đang rỗng (`len(room.waiting) == 0`) | `test_em_peek_next_hang_cho_rong` | FAILED (`IndexError: deque index out of range` thay vì trả `None`) | **sửa** | Dòng `return room.waiting[0]` thiếu kiểm tra rỗng $\rightarrow$ thêm `if len(room.waiting) == 0: return None` ở đầu hàm | PASSED |
| `move_all_to_backup` | Hàng chờ rất dài ($n = 25\,000, 50\,000, 100\,000$ thí sinh) | Đo thời gian bằng `timeit` | Kết quả đúng nhưng chạy chậm theo $O(n^2)$ ($n$ tăng 2 lần thì thời gian tăng ~4 lần) | **sửa** | Vòng lặp `while queue: moved.append(queue.pop(0))` tốn $O(n^2)$ $\rightarrow$ bỏ vòng lặp, dùng `moved = list(room.waiting)` rồi `room.waiting.clear()` ($O(n)$) | PASSED, chạy nhanh theo $O(n)$ |
| `waiting_position` | Hàng chờ rỗng, thí sinh ở đầu/cuối hàng, hoặc không có trong hàng | Test có sẵn & kiểm tra biên rỗng | PASSED (trả đúng vị trí từ 1 hoặc `None`, độ phức tạp $O(n)$ hợp lý) | **giữ** | Không có lỗi; giữ nguyên toàn bộ mã nguồn | PASSED |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | *(điền số đo)* | — | *(điền số đo)* | — |
| 50 000 | *(điền số đo)* | *(~4.0x)* | *(điền số đo)* | *(~2.0x)* |
| 100 000 | *(điền số đo)* | *(~4.0x)* | *(điền số đo)* | *(~2.0x)* |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: `6 passed`

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Bộ test do AI tự viết chỉ kiểm tra các trường hợp thông thường (happy path) với kích thước dữ liệu nhỏ, đồng thời kiểm tra hàm `note` theo đúng logic sai (`appendleft`) mà chính AI đặt ra. Các test này bỏ sót trường hợp biên như hàng chờ rỗng, nhật ký đầy sức chứa (`maxlen`), và hiệu năng $O(n^2)$ khi dữ liệu lớn.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: *"Hãy phân tích 4 hàm trong ai_phong_thi.py với các trường hợp biên (hàng chờ rỗng, nhật ký đầy, hàng chờ rất dài) và gợi ý cách viết unit test."*
- Chỗ không đồng ý và bằng chứng: AI lập luận trong docstring đầu tệp rằng *"dùng `appendleft` để dòng mới nhất luôn ở vị trí 0, đọc nhật ký cho tiện"*, nhưng điều này mâu thuẫn với quy ước của `ExamRoom` (dòng mới nằm bên phải để `recent_log` đọc từ cuối lên) và làm `deque(maxlen=...)` xóa nhầm dòng mới nhất ở bên phải khi đầy — đã chứng minh bằng `test_em_note_thu_tu_va_khi_nhat_ky_day`.