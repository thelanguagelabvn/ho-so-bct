---
name: bct-kiem-tra-web
description: Rà website hoặc ứng dụng bán hàng theo Luật Thương mại điện tử 2025 và Nghị định 248/2026/NĐ-CP trước khi nộp hồ sơ Bộ Công Thương, trả về bảng đạt, thiếu, cần sửa theo từng điều. Dùng khi người dùng muốn biết web mình thiếu gì để nộp online.gov.vn, vừa sửa xong chính sách, hoặc bị Sở trả hồ sơ và cần soát lại.
---

# Rà website

Danh sách phải có: [quy-dinh.md](../../tai-lieu/quy-dinh.md). Giữ luật chung trong [bct-ho-so](../bct-ho-so/SKILL.md).

## 1. Chạy script

```
python scripts/kiem_tra_web.py <thư mục hồ sơ>/ho-so.json
```

Đường dẫn `scripts/` tính từ gốc bộ skill (hai cấp trên tệp này). Script mở từng trang bằng trình duyệt sạch, chưa đăng nhập, cài tiếng Anh, giống máy của người duyệt. Nó báo trang lỗi, trang bắt đăng nhập, trang không ra tiếng Việt, thông tin chủ quản và link chính sách thiếu ở trang chủ, câu rào đón về thuế. Chữ từng trang được lưu vào `kiem-tra/` cạnh `ho-so.json`.

Script chỉ bắt lỗi thô. **Đạt script chưa phải là đạt.** Web chặn công cụ tự động thì không tìm cách vượt: nhờ người dùng mở trang và gửi nội dung, hoặc đọc mã nguồn của chính web đó.

## 2. Đọc từng trang chính sách

Đọc chữ đã lưu, đối chiếu từng ô trong quy-dinh.md. Ô nào không áp dụng thì ghi lý do. Chú ý:

- Có số cụ thể (ngày, giờ, phần trăm) hay chỉ hứa chung chung?
- Hai trang có nói ngược nhau không, nhất là thời hạn hoàn tiền?
- Chính sách có khớp cách web chạy thật không?

## 3. Đi thử luồng mua

Đi tới trước bước trả tiền, **không đặt đơn thật**:

1. Có màn xem lại đơn trước khi hiện mã QR hay chuyển sang cổng thanh toán không?
2. Màn đó đủ tên, số lượng, thời hạn cung cấp, khuyến mại, thuế, phí khác, tổng tiền, cách trả không?
3. Đổi được gói, số lượng, cách trả không?
4. Ô đồng ý có để trống sẵn không? Chưa tích thì có đặt được không?
5. Đặt xong xem lại đơn trong tài khoản được không? (Hỏi người dùng nếu không thử được.)
6. Màn tạo tài khoản có bước đồng ý điều khoản không? Thử cả đăng nhập bằng Google, Facebook lần đầu.

Màn chỉ hiện sau khi đăng nhập thì người duyệt có thể không thấy: ghi lại để chụp ảnh kèm hồ sơ.

## 4. Báo kết quả

| Yêu cầu | Ở đâu trên web | Kết quả | Cần làm |
|---|---|---|---|

Kết quả là một trong: Đạt, Thiếu, Sửa câu chữ, Không áp dụng, Chưa kiểm được. Xếp mục phải sửa lên đầu. Nói rõ chỗ nào chưa kiểm được, không ghi Đạt cho chỗ chỉ suy ra.
