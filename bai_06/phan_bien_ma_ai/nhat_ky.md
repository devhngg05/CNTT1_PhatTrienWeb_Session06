# Nhật ký giữ - sửa - loại bỏ: trang đặt móc khóa Len Sợi Nhỏ

Họ tên: [Điền họ tên của bạn]
Lớp: CNTT1

Mỗi dòng là một đoạn mã bạn đã soát. Ít nhất 6 dòng, trong đó ít nhất 2 dòng "Giữ".
Cột bằng chứng ghi điều công cụ báo hoặc điều bạn thấy khi thử: tên mục của script, thông báo của trình kiểm, ô mà trình duyệt dừng lại khi bấm gửi, vai trò và số vùng trong ngăn Accessibility.

| Đoạn mã (dòng) | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| `<form action="/dat-moc-khoa" method="post">` (dòng 53) | Giữ | Đơn hàng có họ tên, số điện thoại: dữ liệu cá nhân không nằm trên địa chỉ và lịch sử | Đổi tạm sang `get`, mở tệp trực tiếp, gửi thử: địa chỉ hiện `ho_ten=...`; trả lại `post` thì địa chỉ không có dữ liệu |
| `<meta name="viewport" content="width=device-width, initial-scale=1.0">` (dòng 5) | Giữ | Khách trong nhóm lớp đặt hàng bằng điện thoại nên cần khai báo viewport để trang không bị thu nhỏ | Script đạt mục `Thẻ viewport trong head`; mở chế độ thiết bị 390 px trên trình duyệt chữ đọc rõ, không phải cuộn ngang |
| `<div class="menu">...</div>` (dòng 11–17) | Sửa | Dùng `div` cho thanh điều hướng khiến trình đọc màn hình không nhận ra vùng điều hướng; cần đổi sang thẻ ngữ nghĩa `<nav>` (không dùng `role="..."`) | Script báo chưa đạt `Không dùng div có tên vùng thay cho thẻ ngữ nghĩa` (`<div>` dòng 11 có class `"menu"`); ngăn Accessibility ban đầu chỉ có 4 vùng (`banner`, `main`, `complementary`, `contentinfo`), sau khi sửa thành `<nav>` lên đủ 5 vùng (thêm `navigation`) |
| `<label for="ho-ten">Họ tên</label>` và `<input type="text" id="ho-ten" name="ho_ten" minlength="2" required>` (dòng 55–56) | Giữ | Nhãn gắn đúng ô (`for` trùng `id`), bắt buộc nhập và chặn tên 1 ký tự | Bấm chữ "Họ tên" con trỏ vào đúng ô; để trống hoặc gõ 1 ký tự rồi bấm "Gửi đơn" thì trình duyệt chặn ngay ô này; ngăn Accessibility hiện vai trò `textbox`, Name `"Họ tên"` |
| `<label for="email">Email</label>` và `<input type="email" id="thu-dien-tu" name="email" ...>` (dòng 59–60) | Sửa | `for="email"` không trùng `id="thu-dien-tu"`, nên nhãn không gắn với ô nhập; khách bấm chữ "Email" không vào ô và trình đọc màn hình không đọc được tên ô. Đổi `id="thu-dien-tu"` thành `id="email"` | Script báo chưa đạt `Ô nào cũng có nhãn, for của nhãn trùng id của ô`; W3C báo lỗi dòng 59 `The value of the “for” attribute of the “label” element must be the ID of a non-hidden form control.`; bấm chữ "Email" con trỏ không vào ô; ngăn Accessibility hiện Name trống. Sau khi sửa: W3C 0 lỗi, 0 cảnh báo; bấm nhãn con trỏ vào ô; Accessibility hiện Name `"Email"` |
| `<input type="tel" id="so-dien-thoai" name="so_dien_thoai" pattern="0[0-9]{10}" placeholder="0912345678" required>` (dòng 64) | Sửa | Biểu thức `0[0-9]{10}` đòi số `0` cộng thêm 10 chữ số (tổng 11 chữ số), trong khi số điện thoại hợp lệ ở Việt Nam và chữ gợi ý `0912345678` chỉ có 10 chữ số; khách nhập đúng vẫn bị chặn không gửi được đơn, Vân mất đơn hoặc nhận số sai không gọi giao hàng được. Sửa thành `pattern="0[0-9]{9}"` (không xóa `pattern` để vẫn chặn số sai định dạng) | Điền đủ dữ liệu hợp lệ với số `0912345678` rồi bấm "Gửi đơn": trình duyệt chặn lại ngay ô Số điện thoại báo không khớp định dạng; sau khi sửa thành `pattern="0[0-9]{9}"`, nhập `0912345678` gửi được (rời trang tới `/dat-moc-khoa`), còn nhập thiếu chữ số như `091234567` vẫn bị chặn |
| Hai nút chọn `type="radio"` cùng `name="cach_nhan"` (`nhan-tai-lop` có `required`, `giao-tan-noi`) (dòng 80–83) | Giữ | Cùng `name="cach_nhan"` nên khách chỉ chọn được 1 trong 2 cách nhận hàng, `required` đảm bảo không bỏ sót; giữ nguyên `value="tai_lop"` và `value="giao_tan_noi"` | Không chọn nút nào rồi bấm "Gửi đơn" thì trình duyệt chặn ở nút `Nhận tại lớp`; bấm chữ từng nhãn đều chọn đúng nút; ngăn Accessibility hiện vai trò `radio` với Name `"Nhận tại lớp"` và `"Giao tận nơi"` |
| `<aside id="hoi-dap">` và `<footer>` (dòng 94–100) | Giữ | Dùng đúng thẻ ngữ nghĩa cho phần Hỏi đáp (nội dung phụ) và chân trang; giữ đủ nội dung văn bản và đích liên kết `#hoi-dap` | Script đạt mục `Liên kết trong trang (#...) trỏ tới id có thật`; ngăn Accessibility nhận đúng vai trò `complementary` cho `<aside>` và `contentinfo` cho `<footer>` |

## Công cụ nào thấy vấn đề nào

| Vấn đề (dòng) | Script | Trình kiểm W3C | Gửi thử biểu mẫu | Ngăn Accessibility |
|---|---|---|---|---|
| `<div class="menu">` dùng thay cho thẻ ngữ nghĩa `<nav>` (dòng 11–17) | Thấy | Không | Không | Thấy |
| Nhãn `for="email"` không khớp `id="thu-dien-tu"` của ô Email (dòng 59–60) | Thấy | Thấy | Thấy | Thấy |
| `pattern="0[0-9]{10}"` đòi 11 chữ số khiến số điện thoại 10 chữ số bị chặn (dòng 64) | Không | Không | Thấy | Không |

## Việc dùng AI (bỏ trống nếu không dùng)

- Tôi đã hỏi: Giải thích thông báo lỗi của trình kiểm W3C ở dòng 59 (`The value of the “for” attribute of the “label” element must be the ID of a non-hidden form control.`) và giải thích vì sao ô Số điện thoại có `pattern="0[0-9]{10}"` lại chặn số `0912345678`.
- Đề xuất tôi giữ, và cách tôi kiểm chứng: Đổi `id="thu-dien-tu"` thành `id="email"` để khớp `for="email"`, và sửa `pattern="0[0-9]{10}"` thành `pattern="0[0-9]{9}"` (số `0` + 9 chữ số = 10 chữ số). Đã tự kiểm chứng bằng `python phan_bien_ma_ai/kiem_tra.py` (đạt 27/27 mục), trình kiểm W3C (0 lỗi, 0 cảnh báo), gửi thử biểu mẫu với số `0912345678` (gửi thành công tới `/dat-moc-khoa`) và kiểm tra ngăn Accessibility (đủ 5 vùng, ô nào cũng có Name trùng nhãn).
- Đề xuất tôi loại, và vì sao: Loại bỏ cách thêm `role="navigation"` vào `<div class="menu">` vì thuộc tính ARIA chưa thuộc phạm vi buổi học và không thay thế được thẻ ngữ nghĩa `<nav>`; loại bỏ gợi ý xóa thuộc tính `pattern` ở ô Số điện thoại vì xóa đi sẽ không còn chặn được khách nhập sai định dạng số điện thoại.
