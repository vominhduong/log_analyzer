import re


# Regex cho định dạng access log phổ biến của Nginx/Apache:
# 127.0.0.1 - - [10/Jun/2026:10:15:32 +0700] "GET /index.html HTTP/1.1" 200 1024
LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] '
    r'"(?P<method>[A-Z]+) (?P<url>\S+) (?P<protocol>[^"]+)" '
    r'(?P<status>\d{3}) (?P<size>\S+)'
)


def parse_log_line(line):
    """Parse một dòng access log và trả về dict dữ liệu.

    Nếu dòng log không đúng định dạng, hàm trả về None để chương trình bỏ qua.
    """
    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None

    data = match.groupdict()

    # Chuyển status code và response size sang số để dễ thống kê.
    data["status"] = int(data["status"])
    data["size"] = 0 if data["size"] == "-" else int(data["size"])

    return data


def parse_log_file(file_path):
    """Đọc file log và parse từng dòng thành danh sách request."""
    parsed_logs = []

    with open(file_path, "r", encoding="utf-8") as log_file:
        for line in log_file:
            log_entry = parse_log_line(line)
            if log_entry:
                parsed_logs.append(log_entry)

    return parsed_logs
