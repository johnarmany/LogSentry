import datetime

failed_count = 0
success_count = 0
invalid_count = 0

with open("generated_auth.log" , "r") as file:

    for log in file:
        parts = log.split()
        if len(parts) != 5:
            print("Invalid log")
            invalid_count += 1
            continue

        timestamp_text =parts[0] + " " + parts[1]
        try:
            timestamp = datetime.datetime.strptime(timestamp_text, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            print("Invalid Time")
            invalid_count += 1
            continue

        username = parts[2]

        ip = parts[3]

        status = parts[4]
        if status not in ("FAILED" , "SUCCESS"):
            print("Invalid Status")
            invalid_count += 1
            continue

        if status == "FAILED":
            failed_count +=1
        elif status == "SUCCESS":
            success_count +=1

        print(timestamp_text + " " + username+ " " + ip + " " + status)
print("\n===== LogSentry Summary =====")
print(f"Successful Logins: {success_count}")
print(f"Failed Logins: {failed_count}")
print(f"Invalid Logs: {invalid_count}")
print(f"Total Lines: {success_count + failed_count + invalid_count}")