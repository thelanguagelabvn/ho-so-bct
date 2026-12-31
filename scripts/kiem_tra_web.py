"""Mở web như một người duyệt lạ: chưa đăng nhập, máy tiếng Anh. Chỉ bắt lỗi thô.

Dùng: python kiem_tra_web.py ho-so.json
Mã thoát: 0 không thấy lỗi thô, 1 có chỗ cần xem, 2 không mở được trang chủ.
"""
import argparse
import re
import sys
import unicodedata

from chung import cac_trang, doc_ho_so, link_hop_le, mo_trinh_duyet

DAU = re.compile(r"[ăâđêôơưàáảãạèéẻẽẹìíỉĩịòóỏõọùúủũụỳýỷỹỵầấẩẫậằắẳẵặềếểễệồốổỗộờớởỡợừứửữự]", re.I)
RAO_DON = re.compile(r"(thuế|vat|gtgt)[^.\n]{0,40}(nếu có|nếu thuộc diện)", re.I)


def gon(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip().lower()


def so(s):
    return re.sub(r"\D", "", s)


def mo(pg, link):
    r = pg.goto(link, wait_until="load", timeout=45000)
    pg.wait_for_timeout(1500)
    return r.status if r else 0, pg.evaluate("document.body.innerText")


def la_tieng_viet(chu):
    chu_cai = sum(c.isalpha() for c in chu)
    return chu_cai > 0 and len(DAU.findall(chu)) / chu_cai > 0.08


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("ho_so")
    hs, goc = doc_ho_so(a.parse_args().ho_so)
    nha = hs["website"]["dia_chi"]
    if not link_hop_le(nha):
        sys.exit("website.dia_chi phải là địa chỉ đầy đủ, ví dụ https://tenmien.vn")
    from playwright.sync_api import sync_playwright

    ra = goc / "kiem-tra"
    ra.mkdir(exist_ok=True)
    loi = []

    def bao(dat, viec):
        print(("  ĐẠT       " if dat else "  CHƯA ĐẠT  ") + viec)
        if not dat:
            loi.append(viec)

    with sync_playwright() as p:
        b = mo_trinh_duyet(p)
        ctx = b.new_context(locale="en-US", viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        print(f"\nTrang chủ {nha}")
        try:
            tt, chu = mo(pg, nha)
        except Exception as e:
            print(f"  Không mở được: {str(e).splitlines()[0]}")
            b.close()
            sys.exit(2)
        (ra / "trang-chu.txt").write_text(chu, encoding="utf-8")
        bao(tt < 400, f"mở được (mã {tt})")
        bao(la_tieng_viet(chu), "hiện tiếng Việt dù máy cài tiếng Anh")
        lk = pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href.split('#')[0].replace(/\\/$/,''))")
        g, cq = gon(chu), hs["chu_quan"]
        gcn = cq["giay_chung_nhan"]
        for ten, gt in (
            ("tên chủ quản", cq["ten"]), ("địa chỉ trụ sở", cq["tru_so"]), ("email", cq["email"]),
            ("ngày cấp giấy chứng nhận", gcn["ngay_cap"]), ("nơi cấp giấy chứng nhận", gcn["noi_cap"]),
            ("tên người đại diện", hs["dai_dien"]["ho_ten"]),
        ):
            if gt:
                bao(gon(gt) in g, f"trang chủ có {ten}")
            else:
                bao(False, f"ho-so.json chưa điền {ten}")
        for ten, gt in (("điện thoại", cq["dien_thoai"]), ("số giấy chứng nhận", gcn["so"])):
            if so(gt):
                bao(so(gt) in so(chu), f"trang chủ có {ten}")
            else:
                bao(False, f"ho-so.json chưa điền {ten}")

        ds = cac_trang(hs)
        for k in ("bao_mat", "khieu_nai", "gia", "thanh_toan", "dieu_kien", "cung_cap_hoan_tien"):
            if not (hs["chinh_sach"].get(k) or {}).get("link"):
                bao(False, f"ho-so.json chưa có link chính sách: {k}")
        for k in ("chu_so_huu", "quyen_nghia_vu"):
            if not hs.get("trang_khac", {}).get(k):
                bao(False, f"ho-so.json chưa có link trang: {k}")
        for k, ten, link in ds:
            print(f"\n{ten}  {link}")
            if not link_hop_le(link):
                bao(False, f"link không đầy đủ: {link}")
                continue
            try:
                tt, chu = mo(pg, link)
            except Exception as e:
                bao(False, f"không mở được {link}: {str(e).splitlines()[0]}")
                continue
            (ra / f"{ten}.txt").write_text(chu, encoding="utf-8")
            bao(tt < 400, f"mở được (mã {tt}) {link}")
            khong_login = not re.search(r"(login|signin|dang-nhap)", pg.url, re.I) and not pg.locator(
                "main input[type=password]:visible").count()
            bao(khong_login, f"không bắt đăng nhập {link}")
            bao(la_tieng_viet(chu), f"hiện tiếng Việt {link}")
            bao(len(gon(chu)) > 400, f"có nội dung, không phải trang trống {link}")
            bao(link.split("#")[0].rstrip("/") in lk, f"trang chủ có link tới {link}")
            m = RAO_DON.search(chu)
            bao(not m, "không có câu thuế rào đón" + (f': "{m.group(0)}"' if m else ""))
            tr = re.findall(r"\[(?:\.\.|…)[^\]]*\]", chu)
            bao(not tr, "không còn chỗ [..] chưa điền")
        b.close()
    print("\nThông tin chủ quản không có ở trang chủ thì trang chủ phải có link dễ thấy tới trang chủ sở hữu.")
    print(f"Chữ từng trang đã lưu ở {ra}")
    print(f"Có {len(loi)} chỗ cần xem lại." if loi else "Không thấy lỗi thô.")
    print("Vẫn phải đọc từng chính sách và đi thử luồng mua theo tai-lieu/quy-dinh.md.")
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
