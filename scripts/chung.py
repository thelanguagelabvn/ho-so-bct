"""Phần dùng chung cho các script."""
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

TEN_CS = {
    "bao_mat": ("4. Chính sách bảo mật", "1-chinh-sach-bao-mat"),
    "khieu_nai": ("5. Phương thức tiếp nhận và giải quyết phản ánh, yêu cầu, khiếu nại", "2-giai-quyet-khieu-nai"),
    "gia": ("6. Chính sách về giá", "3-chinh-sach-gia"),
    "thanh_toan": ("7. Chính sách về thanh toán", "4-chinh-sach-thanh-toan"),
    "dieu_kien": (
        "8. Các điều kiện hoặc hạn chế trong việc cung cấp hàng hóa hoặc dịch vụ trên nền tảng (nếu có)",
        "5-dieu-kien-han-che",
    ),
    "cung_cap_hoan_tien": (
        "9. Chính sách giao hàng, đổi trả và hoàn tiền (áp dụng cho hàng hóa) hoặc phương thức cung cấp dịch vụ, "
        "chính sách chấm dứt dịch vụ và hoàn tiền (áp dụng cho dịch vụ)",
        "6-cung-cap-hoan-tien",
    ),
}
TEN_KHAC = {"chu_so_huu": "7-thong-tin-chu-so-huu", "quyen_nghia_vu": "8-quyen-nghia-vu"}


def doc_ho_so(duong_dan):
    f = Path(duong_dan).resolve()
    if not f.is_file():
        sys.exit(f"Không thấy tệp: {f}")
    try:
        return json.loads(f.read_text(encoding="utf-8-sig")), f.parent
    except json.JSONDecodeError as e:
        sys.exit(f"Tệp JSON sai ở dòng {e.lineno}: {e.msg}")


def cac_trang(hs):
    """(khóa, tên tệp, link) của mọi trang chính sách đã khai link."""
    ds = [(k, TEN_CS[k][1], (hs["chinh_sach"].get(k) or {}).get("link", "")) for k in TEN_CS]
    ds += [(k, v, hs.get("trang_khac", {}).get(k, "")) for k, v in TEN_KHAC.items()]
    da_co, kq = set(), []
    for k, ten, link in ds:
        if link and link not in da_co:
            da_co.add(link)
            kq.append((k, ten, link))
    return kq


def link_hop_le(link):
    p = urlsplit(link)
    return p.scheme in ("http", "https") and bool(p.netloc)


def mo_trinh_duyet(p):
    """Dùng Edge hoặc Chrome có sẵn, không có thì dùng Chromium của Playwright."""
    loi = None
    for kenh in ("msedge", "chrome", None):
        try:
            return p.chromium.launch(channel=kenh) if kenh else p.chromium.launch()
        except Exception as e:  # thử kênh kế tiếp
            loi = e
    sys.exit(f"Không mở được trình duyệt. Cài Chrome, Edge hoặc chạy: playwright install chromium\n{loi}")
