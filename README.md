# Hồ sơ thông báo website với Bộ Công Thương

Bộ skill cho Claude Code, giúp hộ kinh doanh, doanh nghiệp nhỏ, cá nhân kinh doanh tự làm hồ sơ **thông báo nền tảng thương mại điện tử kinh doanh trực tiếp có chức năng đặt hàng trực tuyến** trên [online.gov.vn](https://online.gov.vn).

Căn cứ: Luật Thương mại điện tử 122/2025/QH15 và Nghị định 248/2026/NĐ-CP, hiệu lực từ 1/7/2026. Đối chiếu lần cuối: 31/12/2026.

> Tài liệu tham khảo, không phải tư vấn pháp lý. Dự án độc lập, không thuộc và không được Bộ Công Thương bảo trợ. Dùng bộ này không bảo đảm hồ sơ được xác nhận. Quy định và giao diện cổng có thể đổi: luôn đối chiếu văn bản gốc và hỏi Sở Công Thương nơi bạn đăng ký.

## Dùng cho ai

Dùng được khi website hoặc ứng dụng **tự bán hàng hóa, dịch vụ của chính mình** và khách đặt mua ngay trên đó.

Không dùng cho sàn có người bán khác, mạng xã hội có bán hàng, nền tảng tích hợp hay nền tảng nước ngoài. Các loại đó phải **đăng ký** với Bộ Công Thương, hồ sơ khác hẳn.

## Có gì

| Skill | Việc |
|---|---|
| `bct-ho-so` | Bắt đầu ở đây: xác định đúng thủ tục, hỏi thông tin, dẫn qua bốn bước dưới |
| `bct-kiem-tra-web` | Rà website theo từng điều, chỉ ra chỗ thiếu |
| `bct-soan-chinh-sach` | Soạn các trang chính sách theo cách bạn đang kinh doanh thật |
| `bct-dong-goi` | Làm tờ khai Mẫu số 01, xuất chính sách ra PDF, gộp tài liệu |
| `bct-nop-theo-doi` | Nộp trên cổng, xử lý khi bị trả, gắn biểu tượng, việc phải làm sau đó |

## Cài

```
claude plugin marketplace add thelanguagelabvn/ho-so-bct
claude plugin install ho-so-bct@ho-so-bct
```

Script cần Python 3.10 trở lên và Microsoft Edge, Chrome hoặc Chromium:

```
pip install -r requirements.txt
```

Sau đó mở Claude Code và gõ, ví dụ: *"Giúp tôi làm hồ sơ thông báo website với Bộ Công Thương"*.

Không dùng Claude Code thì vẫn đọc được: xem [quy định rút gọn](tai-lieu/quy-dinh.md), [lỗi hay gặp](tai-lieu/loi-hay-gap.md) và [mẫu chính sách](mau/chinh-sach.md).

## Thông tin cá nhân

Hồ sơ có số CCCD và chữ ký. Hãy để hồ sơ ngoài kho mã nguồn. `.gitignore` ở đây chỉ chặn trong kho này, không chặn ở dự án của bạn. Đừng dán CCCD, tệp đã ký vào issue hay pull request.

## Góp ý

Bị trả hồ sơ vì lý do chưa có trong [lỗi hay gặp](tai-lieu/loi-hay-gap.md) thì mở issue: lý do Sở ghi, ngày, tỉnh, cách bạn sửa. Xóa thông tin cá nhân trước khi gửi.

## Giấy phép

[MIT](LICENSE). Dùng, sửa, chia sẻ tự do.
