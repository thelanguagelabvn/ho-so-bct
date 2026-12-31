"""Xuất từng trang chính sách trên web thật thành PDF A4 trong thư mục tep-nop.

Dùng: python in_chinh_sach.py ho-so.json
"""
import argparse
import html
import sys
from datetime import date

from chung import cac_trang, doc_ho_so, link_hop_le, mo_trinh_duyet

# Giữ vùng nội dung và các thẻ cha của nó, bỏ phần còn lại của trang.
LOC = """([vung, an]) => {
  const v = vung && document.querySelector(vung);
  if (v) for (let e = v; e !== document.body; e = e.parentElement)
    for (const x of [...e.parentElement.children])
      if (x !== e && !['STYLE','LINK','SCRIPT'].includes(x.tagName)) x.remove();
  for (const s of an) document.querySelectorAll(s).forEach(x => { if (!v || !x.contains(v)) x.remove(); });
  document.querySelectorAll('details').forEach(x => x.open = true);
  return !!v;
}"""
CSS = """
html, body { background: #fff !important; height: auto !important; overflow: visible !important; }
h1, h2, h3, h4 { break-after: avoid; }
p, li { orphans: 3; widows: 3; }
tr, img { break-inside: avoid; }
* { animation: none !important; transition: none !important; }
"""


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("ho_so")
    hs, goc = doc_ho_so(a.parse_args().ho_so)
    ds = cac_trang(hs)
    if not ds:
        sys.exit("ho-so.json chưa có link chính sách nào.")
    from playwright.sync_api import sync_playwright

    ra = goc / "tep-nop"
    ra.mkdir(exist_ok=True)
    cau = hs.get("in", {})
    hong = 0
    with sync_playwright() as p:
        b = mo_trinh_duyet(p)
        pg = b.new_page(locale="vi-VN", viewport={"width": 1000, "height": 900})
        pg.emulate_media(media="screen", color_scheme="light")
        for _, ten, link in ds:
            try:
                if not link_hop_le(link):
                    raise ValueError("link không đầy đủ")
                r = pg.goto(link, wait_until="load", timeout=45000)
                if r and r.status >= 400:
                    raise ValueError(f"mã {r.status}")
                pg.wait_for_timeout(1500)
                co = pg.evaluate(LOC, [cau.get("vung", ""), cau.get("an", [])])
                pg.add_style_tag(content=CSS)
                pg.evaluate("document.fonts.ready.then(() => 1)")
                chan = (
                    '<div style="font:8px Arial;color:#555;width:100%;padding:0 18mm;display:flex;'
                    f'justify-content:space-between"><span>{html.escape(link)} · {date.today():%d/%m/%Y}</span>'
                    '<span>Trang <span class="pageNumber"></span>/<span class="totalPages"></span></span></div>'
                )
                f = ra / f"{ten}.pdf"
                pg.pdf(path=str(f), format="A4", print_background=True, display_header_footer=True,
                       header_template="<span></span>", footer_template=chan,
                       margin={"top": "18mm", "bottom": "20mm", "left": "18mm", "right": "18mm"})
                print(f"{f.name}" + ("" if co else "  (không thấy vùng nội dung, đã in cả trang: xem lại in.vung)"))
            except Exception as e:
                hong += 1
                print(f"HỎNG {ten}: {str(e).splitlines()[0]}")
        b.close()
    print(f"\nTệp ở {ra}. Mở từng tệp ra xem trước khi nộp.")
    sys.exit(1 if hong else 0)


if __name__ == "__main__":
    main()
