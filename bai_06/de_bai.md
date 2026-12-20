# S04-B06 [Giỏi] Phản biện trang đặt hàng do AI sinh: móc khóa Len Sợi Nhỏ

- Mức độ: Giỏi (GOOD) · Thời gian dự kiến: 30 phút · Mức AI: AI-2 (được nhờ AI giải thích thông báo của công cụ và đề xuất cách sửa; mọi đề xuất phải tự kiểm chứng và ghi vào nhật ký)
- Kiến thức: Session 01 và Session 03 (thẻ ngữ nghĩa, biểu mẫu, xác thực); trình kiểm W3C, gửi thử, ngăn Accessibility

Tệp phát: `S04_B06.zip`, giải nén rồi mở thư mục `S04_B06/bai_06` (link tải gắn trên LMS)

## 1. Bối cảnh

Bạn Vân cùng lớp đan móc khóa len để bán trong nhóm lớp với tên "Len Sợi Nhỏ". Vân nhờ một trợ lý AI viết trang đặt hàng; mở trên máy tính thấy ổn nên định gửi đường dẫn vào nhóm lớp tối nay. Các bạn sẽ đặt bằng điện thoại, và Vân cần số điện thoại của từng người để gọi lại khi giao. Vân nhờ bạn soát trước.

Nhân vật và cửa hàng trong bài đều là hư cấu.

## 2. Bạn nhận được

Thư mục `phan_bien_ma_ai/`:

- `trang-ai.html`: trang do AI viết. Trang có một số vấn đề thuộc phạm vi Session 01 và Session 03; đề không nói bao nhiêu và ở đâu. Phần lớn trang là đúng.
- `nhat_ky.md`: mẫu nhật ký giữ - sửa - loại bỏ, có sẵn một dòng ví dụ.
- `kiem_tra.py`: script kiểm các quy tắc chung của môn. Thư mục `cong_cu` nằm cạnh thư mục `bai_06`, giữ nguyên.

## 3. Việc cần làm

1. Dùng đủ bốn nguồn bằng chứng: script, trình kiểm W3C, gửi thử biểu mẫu như một khách thật (điền mọi ô bằng dữ liệu hợp lệ của bạn, bấm từng nhãn), ngăn Accessibility (số vùng, vai trò và tên của từng ô). Mỗi công cụ thấy một phần khác nhau; có vấn đề chỉ một công cụ thấy.
2. Với mỗi vấn đề: chỉ ra dòng trong tệp, nêu hậu quả với khách hoặc với Vân, sửa ngay trong `trang-ai.html`.
3. Ghi nhật ký vào `nhat_ky.md`: ít nhất 6 dòng, trong đó ít nhất 2 dòng "Giữ" cho đoạn bạn đã soát và thấy đúng. Cột bằng chứng ghi điều công cụ báo hoặc điều bạn thấy khi thử, không ghi "em thấy".
4. Điền bảng "Công cụ nào thấy vấn đề nào" trong nhật ký, đúng với lần chạy thật của bạn.
5. Nếu có nhờ AI: ghi ở cuối nhật ký bạn đã hỏi gì, đề xuất nào giữ, đề xuất nào loại và vì sao.

Mẫu bảng nhật ký, dòng đầu là ví dụ:

| Đoạn mã (dòng) | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| `<form action="/dat-moc-khoa" method="post">` (dòng 53) | Giữ | Đơn hàng có họ tên, số điện thoại: dữ liệu cá nhân không nằm trên địa chỉ và lịch sử | Đổi tạm sang `get`, mở tệp trực tiếp, gửi thử: địa chỉ hiện `ho_ten=...`; trả lại `post` thì địa chỉ không có dữ liệu |
| ... | Giữ, Sửa hoặc Loại bỏ | ... | Thông báo của công cụ, ô trình duyệt dừng lại, vai trò hoặc tên trong ngăn Accessibility |

## 4. Kết quả mong đợi

- Trình kiểm W3C: 0 lỗi, 0 cảnh báo.
- Ngăn Accessibility: 5 vùng; mỗi ô có tên trùng chữ của nhãn.
- Gửi thử với dữ liệu hợp lệ: trình duyệt rời trang, tới địa chỉ nhận `/dat-moc-khoa`. Bấm chữ của nhãn nào con trỏ cũng vào đúng ô.
- Nội dung của trang không mất câu nào; các ô và giá trị gửi đi giữ nguyên.
- Script báo mọi mục đạt. Script đạt hết chưa có nghĩa là trang đã ổn: nó chỉ kiểm quy tắc chung, không gửi thử biểu mẫu.
- `nhat_ky.md` điền đủ.

## 5. Tự kiểm trước khi nộp

Cách chạy script:

1. VS Code: File, Open Folder, mở thư mục `bai_06`.
2. Menu Terminal, New Terminal.
3. Gõ `python phan_bien_ma_ai/kiem_tra.py` rồi Enter. Windows báo không có lệnh `python` thì thử `py phan_bien_ma_ai/kiem_tra.py`; macOS thử `python3 phan_bien_ma_ai/kiem_tra.py`.

Gửi `trang-ai.html` tới trình kiểm W3C (`https://validator.w3.org/nu/`, chọn "file upload"). Mở trang trực tiếp, gửi thử, mở ngăn Accessibility.

Lỗi thường gặp:

- Chỉ sửa điều trình kiểm báo rồi dừng: trình kiểm không đếm vùng và không bấm gửi.
- Thêm `role="..."` để chữa vùng: ARIA chưa học và không thay được thẻ ngữ nghĩa có sẵn.
- Xóa luôn thuộc tính đang gây chặn cho "hết lỗi": khách gõ sai cũng không bị chặn nữa.
- Nhờ AI viết lại cả trang rồi nộp: nhật ký không có bằng chứng. Mỗi thay đổi phải có một dòng nhật ký.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S04_B06` (ví dụ `CNTT1_IT104_S04_B06`). Gốc kho là nội dung thư mục `phan_bien_ma_ai` sau khi làm: `trang-ai.html` đã sửa, `nhat_ky.md` đã điền. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
