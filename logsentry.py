"""Read, validate and summarize synthetic authentication logs (SkillMe Week 1)."""

import argparse
import datetime
import ipaddress
import re
from pathlib import Path

LOG_PATTERN = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(?P<username>\S+) "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) "
    r"(?P<status>\S+)"
)
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def parse_logs(file_path: Path) -> list[dict]:
    """Parse valid records into dictionaries; count and skip invalid lines."""
    parsed_logs = []
    success_count = 0
    failed_count = 0
    invalid_count = 0
    total_lines = 0

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            total_lines += 1
            match = LOG_PATTERN.fullmatch(line.strip())
            if match is None:
                print(f"[SKIP] Line {line_number}: Invalid log format")
                invalid_count += 1
                continue

            fields = match.groupdict()
            try:
                timestamp = datetime.datetime.strptime(fields["timestamp"], DATE_FORMAT)
                ipaddress.IPv4Address(fields["ip"])
            except ValueError:
                print(f"[SKIP] Line {line_number}: Invalid timestamp or IP")
                invalid_count += 1
                continue

            status = fields["status"]
            if status not in ("SUCCESS", "FAILED"):
                print(f"[SKIP] Line {line_number}: Invalid status ({status})")
                invalid_count += 1
                continue

            parsed_logs.append({
                "timestamp": timestamp,
                "username": fields["username"],
                "ip": fields["ip"],
                "status": status,
            })
            if status == "SUCCESS":
                success_count += 1
            else:
                failed_count += 1

            print(line.rstrip("\n"))

    print("\n===== LogSentry Summary =====")
    print(f"Successful Logins: {success_count}")
    print(f"Failed Logins: {failed_count}")
    print(f"Invalid Logs: {invalid_count}")
    print(f"Total Lines: {total_lines}")
    return parsed_logs


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse and summarize authentication logs.")
    parser.add_argument(
        "log_file", nargs="?", default="sample_auth.log",
        help="Log file to parse (default: sample_auth.log)",
    )
    args = parser.parse_args()
    file_path = Path(args.log_file)
    if not file_path.is_absolute():
        file_path = Path(__file__).resolve().parent / file_path
    if not file_path.is_file():
        parser.error(f"Log file not found: {file_path}")
    parse_logs(file_path)


if __name__ == "__main__":
    main()
