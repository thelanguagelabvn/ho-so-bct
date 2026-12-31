---
name: bct-dong-goi
description: Làm bộ tệp nộp hồ sơ Bộ Công Thương gồm tờ khai Mẫu số 01 (Word), PDF từng trang chính sách, ảnh các bước đặt mua và PDF tài liệu khác gộp chung. Dùng khi web đã đủ chính sách và cần tệp để tải lên online.gov.vn, hoặc cần làm lại tệp sau khi Sở trả hồ sơ.
---

# Đóng gói hồ sơ

Chỉ làm khi web đã đạt `bct-kiem-tra-web`. Giữ luật chung trong [bct-ho-so](../bct-ho-so/SKILL.md). Đường dẫn `scripts/` tính từ gốc bộ skill.

## 1. PDF chính sách

```
python scripts/in_chinh_sach.py <hồ sơ>/ho-so.json
```

Mỗi trang ra một PDF A4 trong `tep-nop/`, chân trang có địa chỉ và số trang. Mở **từng tệp** ra nhìn: đủ nội dung, không cắt chữ, không dính menu hay hộp cookie. Trang có mục cần ẩn thì thêm bộ chọn CSS vào `in.an`; vùng nội dung sai thì sửa `in.vung`.

## 2. Tờ khai Mẫu số 01

```
python scripts/to_khai.py <hồ sơ>/ho-so.json
```

Script dừng và liệt kê nếu còn mục trống. Có `--nhap` để ra bản nháp, chỗ thiếu tô vàng; **bản nháp không được nộp**.

Mỗi mục chính sách trong tờ khai gồm tóm tắt và địa chỉ trang đầy đủ. Tóm tắt phải khớp web.

Người dùng đọc lại, rồi tự ký: in ra ký tay và quét lại, hoặc ký số lên PDF. Không tự ghép chữ ký lấy từ giấy tờ khác. Người dùng yêu cầu dùng ảnh chữ ký của chính họ thì nói rõ Sở có thể đòi bản ký tươi hoặc ký số.

## 3. Ảnh các bước đặt mua

Nên có, nhất là khi màn đặt mua phải đăng nhập mới thấy. Chụp trên web thật: chọn hàng, xem lại đơn, web nhắc khi chưa đồng ý, chân trang có thông tin chủ quản. Che thông tin khách. Không chỉnh sửa nội dung ảnh, không đặt đơn thật chỉ để chụp. Ghép thành một PDF, mỗi ảnh một câu chú thích.

## 4. Gộp tài liệu khác

Gộp theo thứ tự: tờ khai đã ký, trang thông tin chủ sở hữu, điều khoản và quyền nghĩa vụ các bên, ảnh đặt mua, giấy phép (nếu cần).

```
python scripts/gop_pdf.py <hồ sơ>/tep-nop/tai-lieu-khac.pdf to-khai-da-ky.pdf chu-so-huu.pdf dat-mua.pdf
```

Ký số thì **gộp trước, ký sau**. Script từ chối gộp tệp đã ký số vì sẽ làm hỏng chữ ký.

Khi bị trả hồ sơ, thêm một trang đối chiếu ngay sau tờ khai: từng ý Sở yêu cầu, đã sửa ở link nào, mục nào.

## 5. Kiểm lần cuối

- [ ] Tờ khai không còn chỗ trống, đã ký, ngày ký đúng
- [ ] Tên, số, ngày, nơi cấp trùng giấy chứng nhận
- [ ] PDF trùng nội dung đang đăng trên web hôm nay
- [ ] Mỗi tệp không quá 15 MB
- [ ] Logo đúng bản hiện hành, định dạng ảnh
- [ ] Địa chỉ web, link ứng dụng mở được

Báo người dùng danh sách tệp, tệp nào vào mục nào, và tệp nào chứa CCCD.
