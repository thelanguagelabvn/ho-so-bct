---
name: bct-ho-so
description: Dẫn người dùng làm trọn hồ sơ thông báo website, ứng dụng bán hàng với Bộ Công Thương trên online.gov.vn theo Nghị định 248/2026/NĐ-CP. Dùng khi người dùng nói "đăng ký website với Bộ Công Thương", "thông báo website", "hồ sơ BCT", "gắn logo Bộ Công Thương", "online.gov.vn", hay hỏi web bán hàng của mình cần làm thủ tục gì. Chỉ cần một bước riêng thì dùng thẳng skill bct-kiem-tra-web, bct-soan-chinh-sach, bct-dong-goi hoặc bct-nop-theo-doi.
---

# Làm hồ sơ thông báo với Bộ Công Thương

Quy định ở [quy-dinh.md](../../tai-lieu/quy-dinh.md), lỗi đã gặp ở [loi-hay-gap.md](../../tai-lieu/loi-hay-gap.md). Đọc cả hai trước khi bắt đầu.

## Luật chung cho cả bộ skill

- **Chỉ khai sự thật.** Chính sách phải tả đúng cách người dùng đang kinh doanh. Thiếu thông tin thì hỏi, không bịa thời hạn hoàn tiền, số điện thoại hay biện pháp bảo mật.
- **Người dùng tự** gõ mật khẩu, mã xác thực, OTP và số CCCD trên cổng, tự ký tờ khai.
- **Hỏi trước, chờ đồng ý** rồi mới tải tệp lên cổng, lưu, gửi duyệt, gửi thư cho Sở. Gửi rồi không rút được.
- **Hồ sơ để ngoài kho mã nguồn.** Nếu buộc phải ở trong kho thì xác nhận git đã bỏ qua thư mục đó trước khi ghi CCCD.
- **Không gắn biểu tượng Bộ Công Thương** khi chưa được xác nhận.
- Phân biệt rõ điều văn bản ghi, điều người khác kể lại và điều mình đoán. Không tư vấn thuế; câu hỏi về thuế thì chỉ người dùng hỏi cơ quan thuế hoặc kế toán.
- Quy định có thể đã đổi từ ngày đối chiếu ghi trong README. Có công cụ tìm web thì kiểm lại hiệu lực nghị định và hướng dẫn trên cổng.

## 1. Xác định thủ tục

Hỏi, hoặc tự xem web rồi xác nhận lại:

1. Khách có đặt mua ngay trên web, ứng dụng không?
2. Có ai khác ngoài chủ web bán trên đó không?
3. Người dùng có đăng bài, nhắn tin, bán hàng với nhau không?
4. Chủ quản là hộ kinh doanh, doanh nghiệp, tổ chức hay cá nhân? Ở Việt Nam hay nước ngoài?
5. Hàng hóa, dịch vụ có thuộc ngành, nghề kinh doanh có điều kiện không?

| Trường hợp | Làm gì |
|---|---|
| Tự bán của mình, có đặt hàng trực tuyến, trong nước | **Thông báo** với UBND cấp tỉnh: đi tiếp |
| Có người khác bán, mạng xã hội có bán hàng, nền tảng tích hợp | **Đăng ký** với Bộ Công Thương (Điều 25 đến 30): ngoài phạm vi bộ này, nói rõ và dừng |
| Chủ quản nước ngoài | Điều 31 trở đi: ngoài phạm vi, dừng |
| Không có đặt hàng trực tuyến | Không thuộc Điều 23. Khuyên hỏi Sở nếu chưa chắc |
| Có tính năng cộng đồng nhưng không ai bán cho ai | Vùng chưa rõ: khuyên hỏi Sở trước khi nộp |

Ngành, nghề có điều kiện thì cần thêm bản chụp giấy phép (Điều 24.1.b).

## 2. Kiểm tra hồ sơ đã có

Hỏi: tên miền này đã từng nộp chưa? Đang "Chờ duyệt" thì **đừng lập hồ sơ mới**: cổng chặn trùng tên miền. Sang `bct-nop-theo-doi`.

## 3. Lập tệp thông tin

Chép [ho-so.mau.json](../../mau/ho-so.mau.json) thành `ho-so.json` trong thư mục hồ sơ riêng, điền cùng người dùng. Số CCCD để người dùng tự điền vào tệp. Tên, số, ngày, nơi cấp phải chép **đúng từng chữ** từ giấy chứng nhận. Chủ sở hữu tên miền phải tra ở nơi đăng ký tên miền, không đoán.

## 4. Đi lần lượt

1. `bct-kiem-tra-web`: tìm chỗ thiếu.
2. `bct-soan-chinh-sach`: soạn, sửa, đưa lên web thật.
3. Chạy lại `bct-kiem-tra-web` trên web thật.
4. `bct-dong-goi`: chỉ làm khi web đã xong, để PDF khớp với web.
5. `bct-nop-theo-doi`.

Cuối mỗi bước, báo: đã xong gì, còn thiếu gì, người dùng phải tự làm gì.
