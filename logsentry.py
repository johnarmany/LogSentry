import datetime
import re

failed_count = 0
success_count = 0
invalid_count = 0
parsed_logs = []

# Regex extracts the four fields required by SkillMe.
log_pattern = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(?P<username>\S+) "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) "
    r"(?P<status>\S+)"
)

# Use "generated_auth.log" here to analyze newly generated logs.
log_file = "sample_auth.log"

with open(log_file, "r") as file:

    for log in file:
        parts = log.split()
        if len(parts) != 5:
            print("Invalid log")
            invalid_count += 1
            continue

        match = log_pattern.fullmatch(log.strip())
        if not match:
            print("Invalid log")
            invalid_count += 1
            continue

        timestamp_text = match.group("timestamp")
        try:
            timestamp = datetime.datetime.strptime(timestamp_text, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            print("Invalid Time")
            invalid_count += 1
            continue

        username = match.group("username")

        ip = match.group("ip")

        status = match.group("status")
        if status not in ("FAILED", "SUCCESS"):
            print("Invalid Status")
            invalid_count += 1
            continue

        # Each valid log is saved as a dictionary in a list.
        parsed_logs.append({
            "timestamp": timestamp,
            "username": username,
            "ip": ip,
            "status": status,
        })

        if status == "FAILED":
            failed_count += 1
        elif status == "SUCCESS":
            success_count += 1

        print(timestamp_text + " " + username + " " + ip + " " + status)
print("\n===== LogSentry Summary =====")
print(f"Successful Logins: {success_count}")
print(f"Failed Logins: {failed_count}")
print(f"Invalid Logs: {invalid_count}")
print(f"Total Lines: {success_count + failed_count + invalid_count}")
