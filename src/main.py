import sys

from analyzer import analyze_logs
from parser import parse_log_file
from reporter import print_report, save_csv_report, save_json_report


LOG_FILE = "logs/access.log"
JSON_REPORT = "reports/report.json"
CSV_REPORT = "reports/report.csv"


def main():
    """Điểm bắt đầu của chương trình."""
    # Giúp terminal Windows in tiếng Việt không bị lỗi encoding.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")

    logs = parse_log_file(LOG_FILE)
    report = analyze_logs(logs)

    print_report(report)
    save_json_report(report, JSON_REPORT)
    save_csv_report(report, CSV_REPORT)

    print(f"\nĐã xuất report ra {JSON_REPORT} và {CSV_REPORT}")


if __name__ == "__main__":
    main()
