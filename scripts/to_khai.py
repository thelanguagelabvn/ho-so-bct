"""Làm tờ khai Mẫu số 01 (Phụ lục II, Nghị định 248/2026/NĐ-CP) dạng Word từ ho-so.json.

Dùng: python to_khai.py ho-so.json [--nhap]
Còn mục trống thì dừng và liệt kê. --nhap: vẫn làm, tô vàng chỗ thiếu, không được nộp.
"""
import argparse
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

from chung import TEN_CS, doc_ho_so

LOAI = "nền tảng thương mại điện tử kinh doanh trực tiếp có chức năng đặt hàng trực tuyến"


class ToKhai:
    def __init__(self, goc):
        self.goc, self.thieu, self.d = goc, [], Document()
        s = self.d.sections[0]
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Cm(3), Cm(2), Cm(2), Cm(2)
        n = self.d.styles["Normal"]
        n.font.name, n.font.size = "Times New Roman", Pt(13)
        n.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        n.paragraph_format.space_after, n.paragraph_format.line_spacing = Pt(6), 1.1

    def gt(self, p, v, ten, dam=False, co=None):
        """Ghi giá trị; trống thì ghi nhận thiếu và tô vàng."""
        v = str(v or "").strip()
        r = p.add_run(v or f"(thiếu: {ten})")
        r.bold = dam
        if co:
            r.font.size = Pt(co)
        if not v:
            self.thieu.append(ten)
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW

    def p(self, t="", dam=False, al=None, giu=False, ngh=False):
        x = self.d.add_paragraph()
        r = x.add_run(t)
        r.bold, r.italic = dam, ngh
        x.paragraph_format.keep_with_next = giu
        if al is not None:
            x.alignment = al
        return x

    def dong(self, nhan, v, ten=None):
        self.gt(self.p(f"- {nhan}: "), v, ten or nhan, dam=True)

    def logo(self, p, f, ten, rong):
        if not f:
            return self.gt(p, "", ten)
        try:
            p.add_run().add_picture(str(self.goc / f), width=Cm(rong))
        except Exception:
            self.gt(p, "", f"{ten} (không mở được ảnh {f}; dùng PNG hoặc JPG)")

    def bang(self, dau, hang, rong):
        t = self.d.add_table(rows=1 + len(hang), cols=len(rong))
        t.style, t.autofit = "Table Grid", False
        for i, h in enumerate([dau] + hang):
            t.rows[i]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for j, v in enumerate(h):
                c = t.cell(i, j)
                c.width = Cm(rong[j])
                x = c.paragraphs[0]
                x.paragraph_format.space_after = Pt(2)
                if callable(v):
                    v(x)
                else:
                    r = x.add_run(v)
                    r.bold, r.font.size = i == 0, Pt(12)
        self.p().paragraph_format.space_after = Pt(0)


def lam(hs, goc):
    k = ToKhai(goc)
    cq, gcn, dd, w = hs["chu_quan"], hs["chu_quan"]["giay_chung_nhan"], hs["dai_dien"], hs["website"]
    pt = dd if hs["phu_trach"] == "trung" else hs["phu_trach"]
    k.p("Mẫu số 01", ngh=True, al=AL.RIGHT)
    k.p("TỜ KHAI THÔNG BÁO\nNỀN TẢNG THƯƠNG MẠI ĐIỆN TỬ KINH DOANH TRỰC TIẾP\nCÓ CHỨC NĂNG ĐẶT HÀNG TRỰC TUYẾN", True, AL.CENTER)
    k.p(f"Phần 1. Thông tin chủ quản {LOAI}", True, giu=True)
    k.p("1. Thông tin chủ quản nền tảng thương mại điện tử:", giu=True)
    k.dong("Tên chủ quản nền tảng", cq["ten"])
    x = k.p("- Số, ngày cấp, nơi cấp Giấy chứng nhận đăng ký doanh nghiệp (đối với doanh nghiệp) hoặc Quyết định thành lập "
            "(đối với tổ chức) hoặc Giấy chứng nhận đăng ký hộ kinh doanh: ")
    for truoc, kh, ten in (("số ", "so", "số giấy chứng nhận"), (", cấp ngày ", "ngay_cap", "ngày cấp"),
                           (", nơi cấp: ", "noi_cap", "nơi cấp")):
        x.add_run(truoc)
        k.gt(x, gcn[kh], ten, dam=True)
    k.dong("Địa chỉ trụ sở chính", cq["tru_so"])
    k.dong("Email tiếp nhận thông tin", cq["email"])
    k.p("2. Thông tin người đại diện pháp luật và người chịu trách nhiệm quản lý và vận hành nền tảng:", giu=True)

    def o(ng, kh, ten):
        return lambda x: k.gt(x, ng.get(kh), ten, co=12)

    muc = (("ho_ten", "Họ và tên"), ("chuc_danh", "Chức danh"), ("cccd", "Số CCCD/số hộ chiếu"),
           ("dia_chi", "Địa chỉ"), ("dien_thoai", "Số điện thoại"), ("email", "Email"))
    k.bang(["STT", "Nội dung", "Người đại diện pháp luật", "Người chịu trách nhiệm quản lý và vận hành nền tảng"],
           [[str(i), t, o(dd, kh, f"{t} (đại diện)"), o(pt, kh, f"{t} (phụ trách)")] for i, (kh, t) in enumerate(muc, 1)],
           [1.2, 3.4, 5.7, 5.7])

    k.p("Phần 2. Thủ tục hành chính cần thực hiện", True, giu=True)
    k.p(f"☒ Thông báo {LOAI} (tiếp tục khai báo phần 3)")
    k.p(f"☐ Sửa đổi, bổ sung thông tin đã thông báo về hoạt động {LOAI} (tiếp tục khai báo phần 3)")
    k.p(f"☐ Chấm dứt thông báo {LOAI} (tiếp tục khai báo phần 4)")

    k.p("Phần 3. Thông tin nền tảng", True, giu=True)
    k.p("1. Tên miền của website hoặc tên ứng dụng thương mại điện tử:", giu=True)
    k.p("a) Đối với website", giu=True)
    k.dong("Địa chỉ website", w["dia_chi"] if w["dia_chi"] != "https://" else "")
    k.dong("Chủ sở hữu tên miền", w["chu_ten_mien"])
    k.logo(k.p("- Logo: "), w["logo"], "logo website", 4)
    k.dong("Đơn vị cung cấp dịch vụ Hosting", w["hosting"])
    k.p("b) Đối với ứng dụng", giu=True)
    ud = [u for u in hs.get("ung_dung", []) if u.get("ten") or u.get("link")]
    if ud:
        k.bang(["STT", "Tên ứng dụng", "Hệ điều hành", "Địa chỉ lưu trữ hoặc tải ứng dụng", "Logo"],
               [[str(i), o(u, "ten", f"tên ứng dụng {i}"), o(u, "he_dieu_hanh", f"hệ điều hành ứng dụng {i}"),
                 o(u, "link", f"link ứng dụng {i}"),
                 lambda x, u=u, i=i: k.logo(x, u.get("logo"), f"logo ứng dụng {i}", 1.4)]
                for i, u in enumerate(ud, 1)], [1.2, 3.3, 2.3, 6.9, 2.3])
    else:
        k.p("Không có ứng dụng.")
    for t, v in (("2. Loại hàng hóa hoặc dịch vụ được giao dịch trên nền tảng", hs["loai_hang"]), ("3. Ngôn ngữ", hs["ngon_ngu"])):
        k.p(t, True, giu=True)
        k.gt(k.p(), v, t)
    for kh, (t, _) in TEN_CS.items():
        cs = hs["chinh_sach"].get(kh) or {}
        k.p(t, True, giu=True)
        k.gt(k.p("Toàn văn: ", giu=True), cs.get("link"), f"link mục {t[:2]}")
        tt = [s for s in cs.get("tom_tat", []) if s.strip()]
        if not tt:
            k.gt(k.p(), "", f"tóm tắt mục {t[:2]}")
        for s in tt:
            k.p(f"- {s}").alignment = AL.JUSTIFY
    k.p("10. Nội dung khác (nếu có)", True, giu=True)
    kh = hs.get("trang_khac", {})
    khac = [f"{t}: {kh[c]}" for c, t in (("quyen_nghia_vu", "Quyền và nghĩa vụ của các bên"),
                                         ("chu_so_huu", "Thông tin chủ sở hữu")) if kh.get(c)] + hs.get("noi_dung_khac", [])
    for s in khac or ["Không có."]:
        k.p(s)
    k.p("Phần 4. Lý do chấm dứt", True, giu=True)
    k.p("Không áp dụng.")
    k.p("Phần 5. Cam kết", True, giu=True)
    x = k.p(al=AL.JUSTIFY, giu=True)
    k.gt(x, cq["ten"], "tên chủ quản")
    x.add_run(" cam kết chịu trách nhiệm về tính chính xác của các thông tin cung cấp nêu trên cùng các tài liệu kèm theo và "
              "cam kết tuân thủ các quy định của pháp luật về thương mại điện tử và pháp luật có liên quan./.")
    # Mẫu trong nghị định không có ô ký; thêm vào vì có hồ sơ bị trả do tờ khai chưa ký.
    ky = hs["ky"]
    t = k.d.add_table(rows=1, cols=2)
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    c = t.cell(0, 1)
    x = c.paragraphs[0]
    x.alignment = AL.CENTER
    k.gt(x, ky["noi"], "nơi ký")
    x.add_run(", ngày " + (ky["ngay"] or "..... tháng ..... năm ........")).italic = True
    x = c.add_paragraph()
    x.alignment = AL.CENTER
    k.gt(x, (ky["chuc_danh"] or dd["chuc_danh"]).upper(), "chức danh người ký", dam=True)
    x = c.add_paragraph("(Ký và ghi rõ họ tên)")
    x.alignment = AL.CENTER
    x = c.add_paragraph("\n\n\n")
    x = c.add_paragraph()
    x.alignment = AL.CENTER
    k.gt(x, dd["ho_ten"], "họ tên người ký", dam=True)
    return k


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("ho_so")
    a.add_argument("--nhap", action="store_true", help="vẫn làm bản nháp khi còn thiếu")
    a = a.parse_args()
    hs, goc = doc_ho_so(a.ho_so)
    k = lam(hs, goc)
    thieu = list(dict.fromkeys(k.thieu))
    if thieu:
        print("Còn thiếu:\n" + "\n".join(f"- {t}" for t in thieu))
        if not a.nhap:
            sys.exit("\nChưa làm tờ khai. Điền đủ rồi chạy lại, hoặc thêm --nhap để xem thử.")
    ra = goc / "tep-nop"
    ra.mkdir(exist_ok=True)
    f = ra / ("NHAP-khong-nop-to-khai.docx" if thieu else "to-khai-mau-so-01-de-ky.docx")
    k.d.save(str(f))
    print(f"\nĐã làm {f}\n" + ("Bản nháp, không được nộp." if thieu else "Đọc lại, ký, rồi xuất hoặc quét thành PDF."))


if __name__ == "__main__":
    main()
