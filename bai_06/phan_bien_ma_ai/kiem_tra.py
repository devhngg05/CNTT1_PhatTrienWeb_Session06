"""Phần 7 - kiểm các quy tắc chung của môn trên trang do AI sinh.
    python kiem_tra.py              kiểm trang-ai.html nằm cạnh tệp này
    python kiem_tra.py duong/dan/trang-ai.html

Script này chỉ kiểm quy tắc chung áp dụng cho mọi trang có biểu mẫu và thẻ ngữ nghĩa của môn; nó không biết
trang trông thế nào, không bấm gửi biểu mẫu, không đọc cây trợ năng. Kết quả của script là một trong bốn nguồn
bằng chứng của bài, cùng với trình kiểm W3C, gửi thử biểu mẫu và ngăn Accessibility của trình duyệt.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục Bai thuc hanh.")

k = BaiKiem(__file__, "Bài tập Session 04, phần 7 (trang do AI sinh)", mac_dinh="trang-ai.html")
k.bo_khung()
k.dong_the()
k.long_nhau()
k.khong_dung_s03(cho_phep=("minlength",))
k.dan_y()
k.mot_main()
k.head_dung_cho()
k.khong_div_thay_vung()
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.o_trong_bieu_mau()
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()
k.moi_anh_va_lien_ket()
k.moi_bang()
k.ket_luan()
