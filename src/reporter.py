import csv
import json
import os


def print_report(report):
    """In report ra terminal theo format dễ đọc."""
    print("\n===== LOG ANALYZER REPORT =====")
    print(f"Tổng request: {report['total_requests']}")

    print("\n--- Status code ---")
    for status, count in report["status_codes"].items():
        print(f"{status}: {count}")

    print("\n--- Top IP truy cập nhiều nhất ---")
    for item in report["top_ips"]:
        print(f"{item['ip']}: {item['request_count']} request")

    print("\n--- Top URL được gọi nhiều nhất ---")
    for item in report["top_urls"]:
        print(f"{item['url']}: {item['request_count']} request")

    print("\n--- Error logs (status >= 400) ---")
    for log in report["error_logs"]:
        print(_format_log(log))

    print("\n--- Server errors (status >= 500) ---")
    for log in report["server_errors"]:
        print(_format_log(log))

    print(
        f"\n--- Suspicious IP (request > {report['suspicious_threshold']}) ---"
    )
    if not report["suspicious_ips"]:
        print("Không phát hiện IP đáng nghi.")
    for item in report["suspicious_ips"]:
        print(f"{item['ip']}: {item['request_count']} request")


def save_json_report(report, file_path):
    """Xuất report ra file JSON."""
    _ensure_parent_dir(file_path)
    with open(file_path, "w", encoding="utf-8") as json_file:
        json.dump(report, json_file, ensure_ascii=False, indent=2)


def save_csv_report(report, file_path):
    """Xuất report ra file CSV đơn giản, chia theo từng section."""
    _ensure_parent_dir(file_path)
    with open(file_path, "w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)

        writer.writerow(["section", "key", "value"])
        writer.writerow(["summary", "total_requests", report["total_requests"]])

        for status, count in report["status_codes"].items():
            writer.writerow(["status_code", status, count])

        for item in report["top_ips"]:
            writer.writerow(["top_ip", item["ip"], item["request_count"]])

        for item in report["top_urls"]:
            writer.writerow(["top_url", item["url"], item["request_count"]])

        for item in report["suspicious_ips"]:
            writer.writerow(["suspicious_ip", item["ip"], item["request_count"]])

        for log in report["error_logs"]:
            writer.writerow(["error_log", log["ip"], _format_log(log)])

        for log in report["server_errors"]:
            writer.writerow(["server_error", log["ip"], _format_log(log)])


def _format_log(log):
    """Format một log entry thành một dòng ngắn để in hoặc ghi CSV."""
    return (
        f"{log['ip']} [{log['time']}] "
        f"\"{log['method']} {log['url']} {log['protocol']}\" "
        f"{log['status']} {log['size']}"
    )


def _ensure_parent_dir(file_path):
    """Tạo thư mục cha nếu chưa tồn tại."""
    parent_dir = os.path.dirname(file_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)
