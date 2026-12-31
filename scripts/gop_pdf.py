"""Gộp nhiều PDF thành một. Từ chối tệp đã ký số vì gộp sẽ làm hỏng chữ ký.

Dùng: python gop_pdf.py ra.pdf vao-1.pdf vao-2.pdf ...
"""
import argparse
import sys
from pathlib import Path

import pymupdf

MB_TOI_DA = 15


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("ra")
    a.add_argument("vao", nargs="+")
    a = a.parse_args()
    ra = Path(a.ra).resolve()
    m = pymupdf.open()
    for v in a.vao:
        f = Path(v).resolve()
        if f == ra:
            sys.exit("Tệp ra trùng tệp vào.")
        if not f.is_file():
            sys.exit(f"Không thấy tệp: {f}")
        d = pymupdf.open(f)
        if d.needs_pass:
            sys.exit(f"Tệp có mật khẩu: {f.name}")
        if d.get_sigflags() > 0:
            sys.exit(f"{f.name} đã ký số. Gộp bản chưa ký trước, rồi ký số tệp gộp.")
        m.insert_pdf(d)
        print(f"{f.name}: {len(d)} trang")
    ra.parent.mkdir(parents=True, exist_ok=True)
    m.save(ra, garbage=3, deflate=True)
    mb = ra.stat().st_size / 1e6
    print(f"Đã gộp {len(m)} trang, {mb:.1f} MB: {ra}")
    if mb > MB_TOI_DA:
        sys.exit(f"Quá {MB_TOI_DA} MB, cổng có thể không nhận. Giảm độ phân giải ảnh rồi gộp lại.")


if __name__ == "__main__":
    main()
