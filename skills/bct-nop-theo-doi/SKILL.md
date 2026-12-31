---
name: bct-nop-theo-doi
description: Hướng dẫn hoặc hỗ trợ nộp hồ sơ thông báo website trên online.gov.vn, kiểm trạng thái, xử lý khi bị trả, khi cổng báo trùng tên miền, soạn thư gửi Sở Công Thương, gắn biểu tượng đã thông báo và nhắc việc sau khi được xác nhận. Dùng khi hồ sơ đã sẵn sàng nộp hoặc đang chờ duyệt.
---

# Nộp và theo dõi

Giữ luật chung trong [bct-ho-so](../bct-ho-so/SKILL.md). Lỗi trên cổng: [loi-hay-gap.md](../../tai-lieu/loi-hay-gap.md). Giao diện dưới đây ghi nhận tháng 12/2026; thấy khác thì theo cổng.

Không có công cụ trình duyệt thì đọc từng bước cho người dùng tự làm.

## 1. Tài khoản

1. Đăng ký ở https://dichvucong.moit.gov.vn, chờ duyệt qua email. Người dùng tự tạo và tự đăng nhập.
2. Vào **Chỉnh sửa thông tin DN**, **Danh sách dịch vụ công**, chọn **Thủ tục thông báo, đăng ký TMĐT**, bấm **Lưu thông tin**. Bỏ bước này thì không mở được tờ khai.
3. Ở https://online.gov.vn/auth/login dùng khung **Dành cho doanh nghiệp**. Khung còn lại là của chuyên viên.

## 2. Khai

1. Chọn **Nền tảng TMĐT kinh doanh trực tiếp có đặt hàng trực tuyến**, **Tạo hồ sơ mới**.
2. Người phụ trách trùng người đại diện thì tích ô trùng thông tin. Phần có CCCD để người dùng tự điền.
3. Khai website, ứng dụng, chủ tên miền, đơn vị hosting, loại hàng hóa hoặc dịch vụ, ngôn ngữ. Chép từ `ho-so.json`.
4. Từng mục chính sách: điền tóm tắt và link, đính kèm PDF tương ứng.
5. Tờ khai đã ký và phần bổ sung vào **Tài liệu khác**.
6. Mục nền tảng tích hợp: để trống nếu không tích hợp nền tảng thương mại điện tử nào khác. Đây là cách hiểu của nhóm soạn, chưa có hướng dẫn chính thức.
7. **Lưu nháp** sớm và thường xuyên, vì phiên hay hết hạn.

## 3. Gửi

Mở lại bản nháp, đọc hết, so đủ tệp ở từng mục. Nói với người dùng: **gửi rồi không tự sửa hay rút được**. Người dùng đồng ý mới bấm gửi. Gửi xong, xem danh sách phải ghi "Chờ duyệt"; báo giờ gửi và mã hồ sơ trên địa chỉ trang.

Hạn trả lời là 3 ngày làm việc kể từ khi hồ sơ đầy đủ, hợp lệ. Trừ cuối tuần, ngày lễ khi tính.

## 4. Khi có kết quả

| Trạng thái | Việc |
|---|---|
| Chờ duyệt | Chờ, xem email đã khai. Quá hạn thì gọi Sở. Không lập hồ sơ thứ hai |
| Yêu cầu làm rõ, trả lại | Chép nguyên văn lý do, sửa web, xuất lại PDF, thêm trang đối chiếu, gửi lại trên **chính hồ sơ đó**. Ghi hạn 60 ngày từ lần yêu cầu đầu tiên |
| Từ chối | Đọc lý do; sai thủ tục thì quay lại `bct-ho-so` |
| Đã xác nhận | Sang mục 6 |

## 5. Cần sửa khi đang chờ duyệt

Chỉ Sở trả lại hoặc hủy được. **Đừng bấm "Đề nghị chấm dứt"** để thay cho việc rút hồ sơ: đó là thủ tục chấm dứt thông báo. Soạn thư theo [thu-gui-so.md](../../mau/thu-gui-so.md), tra email, điện thoại của Sở trong mục hỗ trợ trên cổng, để người dùng gửi hoặc duyệt rồi mới gửi. Nên gọi thêm một cuộc.

Trước khi khuyên rút: thiếu sót đó có chắc làm hồ sơ bị trả không? Nếu không, chờ Sở trả lời thường gọn hơn.

## 6. Sau khi được xác nhận

1. Mở chi tiết hồ sơ, mục "Thông tin xác nhận & Liên kết công khai": có nút tải logo, đường dẫn tra cứu công khai và mã nhúng HTML. Bấm biểu tượng phải ra trang thông tin nền tảng trên online.gov.vn. Không vẽ lại, không đổi màu; nền tối thì lót nền trắng.
2. Mở web bằng cửa sổ ẩn danh, bấm thử biểu tượng.
3. Web đã đổi chính sách sau lúc gửi hồ sơ thì làm thủ tục sửa đổi, bổ sung (nút Chỉnh sửa hồ sơ). Còn bản nháp trùng tên miền thì đừng gửi.
4. Hỏi người dùng có muốn đặt lịch nhắc không:
   - trước 15/2 hằng năm: báo cáo năm trước trên hệ thống;
   - trong 20 ngày làm việc khi đổi tên miền, ứng dụng, người phụ trách, giấy chứng nhận, chính sách;
   - xem email và tài khoản cổng thường xuyên: cơ quan hỏi mà quá 30 ngày không trả lời thì có thể bị chấm dứt thông báo.
