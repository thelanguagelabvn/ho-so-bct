---
name: bct-soan-chinh-sach
description: Soạn hoặc sửa các trang chính sách của website bán hàng (chủ sở hữu, bảo mật, quyền nghĩa vụ, khiếu nại, giá, thanh toán, điều kiện, giao hàng đổi trả hoặc cung cấp dịch vụ hoàn tiền) đủ mục theo Nghị định 248/2026/NĐ-CP. Dùng khi người dùng cần viết chính sách để nộp hồ sơ Bộ Công Thương hoặc bị Sở yêu cầu bổ sung nội dung chính sách.
---

# Soạn chính sách

Khung ở [chinh-sach.md](../../mau/chinh-sach.md), mục bắt buộc ở [quy-dinh.md](../../tai-lieu/quy-dinh.md). Giữ luật chung trong [bct-ho-so](../bct-ho-so/SKILL.md).

## 1. Hỏi trước khi viết

Đọc web và mã nguồn (nếu có) để tự trả lời trước, chỉ hỏi phần còn lại, gom một lượt:

- Bán gì, giá bao nhiêu, giá đã gồm thuế chưa (người dùng hỏi thuế hoặc kế toán)?
- Trả tiền bằng cách nào? Có tự gia hạn không?
- Hoàn tiền khi nào, trong mấy ngày, bằng cách nào? Không hoàn khi nào?
- Hàng hóa: giao thế nào, bao lâu, ai chịu phí đổi trả?
- Dịch vụ: mở khi nào, dùng bao lâu, mấy thiết bị, hạn chế gì?
- Kênh nhận khiếu nại nào thật sự có người trả lời? Trả lời trong bao lâu là làm được?
- Thu thập dữ liệu gì, để ở đâu, gửi cho bên nào, giữ bao lâu?

Dữ liệu cá nhân: đối chiếu mã nguồn để thấy đủ dịch vụ bên ngoài (thống kê, thanh toán, gửi thư, AI, lưu trữ). Thời hạn, điều kiện hoàn tiền là quyết định của người dùng: đưa phương án, để họ chọn.

## 2. Viết

- Tiếng Việt thường, câu ngắn, có số cụ thể. Không chép chính sách của web khác.
- Thay hết chỗ `[...]` trong khung. Bỏ mục không áp dụng, hoặc ghi rõ "Không áp dụng vì chỉ bán dịch vụ".
- Giá: viết "đã gồm thuế" hoặc "chưa gồm thuế", không viết "nếu có". Chưa rõ thuế thì chưa viết "thuế GTGT".
- Chủ quản tự bán: nói rõ chủ quản đồng thời là người bán.
- Hộ kinh doanh thì ghi "Hộ kinh doanh", không gọi là công ty.
- Bản dịch tiếng khác phải cùng nội dung với bản tiếng Việt.

## 3. Đưa lên web

- Trang chủ có khối thông tin chủ quản và link tới mọi trang chính sách, gom dưới một tiêu đề dễ thấy.
- Mỗi chính sách một địa chỉ riêng, không cần đăng nhập, không nằm trong hộp thoại.
- Lần đầu vào luôn hiện tiếng Việt.
- Hỏi người dùng trước khi công khai mã số thuế, địa chỉ, điện thoại cá nhân; nói rõ mục nào Điều 4 bắt buộc.

Người dùng duyệt nội dung rồi mới đưa lên. Xong thì chạy `bct-kiem-tra-web` trên web thật.

Web đã được xác nhận mà đổi chính sách: nhắc làm thủ tục sửa đổi, bổ sung trong 20 ngày làm việc (Điều 23.3.d).
