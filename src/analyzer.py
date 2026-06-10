from collections import Counter


def analyze_logs(logs, suspicious_threshold=5, top_limit=5):
    """Tạo các thống kê chính từ danh sách log đã parse."""
    ip_counter = Counter(log["ip"] for log in logs)
    url_counter = Counter(log["url"] for log in logs)
    status_counter = Counter(log["status"] for log in logs)

    error_logs = [log for log in logs if log["status"] >= 400]
    server_errors = [log for log in logs if log["status"] >= 500]

    suspicious_ips = [
        {"ip": ip, "request_count": count}
        for ip, count in ip_counter.items()
        if count > suspicious_threshold
    ]

    return {
        "total_requests": len(logs),
        "status_codes": dict(sorted(status_counter.items())),
        "top_ips": [
            {"ip": ip, "request_count": count}
            for ip, count in ip_counter.most_common(top_limit)
        ],
        "top_urls": [
            {"url": url, "request_count": count}
            for url, count in url_counter.most_common(top_limit)
        ],
        "error_logs": error_logs,
        "server_errors": server_errors,
        "suspicious_ips": suspicious_ips,
        "suspicious_threshold": suspicious_threshold,
    }
