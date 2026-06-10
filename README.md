# Log Analyzer

Log Analyzer là một ứng dụng dùng để phân tích file log, trích xuất thông tin quan trọng và hỗ trợ báo cáo nhanh. Dự án phù hợp để xử lý log server, ứng dụng hoặc log truy cập.

## Nội dung dự án

- Đọc và phân tích nội dung file log theo từng dòng.
- Phân loại thông điệp thành mức độ lỗi (ERROR), cảnh báo (WARNING), thông tin (INFO) hoặc debug (DEBUG).
- Đếm số lần xuất hiện của mỗi loại thông điệp.
- Trích xuất thời gian, mã lỗi, và thông tin liên quan để giúp xác định nguyên nhân sự cố.
- Xuất báo cáo tổng quan cho người dùng dưới dạng văn bản hoặc file đầu ra.

## Tính năng chính

- Hỗ trợ phân tích log dạng văn bản thuần túy.
- Tổng hợp số lượng lỗi, cảnh báo và thông tin.
- Lọc các dòng log theo mức độ quan trọng.
- Hỗ trợ xuất báo cáo ra màn hình hoặc lưu vào file.

## Hướng dẫn sử dụng

1. Chuẩn bị file log ở định dạng văn bản.
2. Mở terminal hoặc command prompt và chuyển tới thư mục dự án.
3. Chạy chương trình với file log làm tham số đầu vào.

Ví dụ:

```bash
python main.py logs/server.log
```

4. Kiểm tra kết quả phân tích được in ra hoặc lưu vào file kết quả.

Nếu muốn ghi báo cáo vào file, bạn có thể chạy chương trình kèm tùy chọn đầu ra, ví dụ:

```bash
python main.py logs/server.log --output report.txt
```

## Cấu trúc log mẫu

Dưới đây là ví dụ một dòng log đơn giản mà chương trình có thể phân tích:

```text
2024-06-10 12:34:56,789 ERROR [app.module] - Lỗi kết nối đến cơ sở dữ liệu
```

Các trường chính:

- Thời gian (timestamp)
- Mức độ log (ERROR, WARNING, INFO, DEBUG)
- Tên module hoặc thành phần
- Nội dung thông điệp

## Yêu cầu

- Python 3.x
- Các thư viện cần thiết (nếu có) được cài đặt qua `pip`.

## Ghi chú

- Nếu cần hỗ trợ thêm tính năng, bạn có thể mở rộng phần phân tích log theo định dạng cụ thể của hệ thống.
- Đảm bảo file log không quá lớn để tránh tốn thời gian xử lý trong môi trường đơn giản.
- Với các file log lớn hơn, nên xử lý theo dòng để giảm bộ nhớ sử dụng.
