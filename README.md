
## LogSentry — Week 1: Reading and Parsing Log Files

LogSentry is a Python-based cybersecurity project for generating, reading, parsing, and analyzing authentication logs.

### Features
- Generate 50 synthetic authentication logs.
- Include a simulated brute-force attack scenario.
- Parse timestamp, username, source IP, and login status.
- Count successful and failed login attempts.
- Handle malformed log entries gracefully.
- Display a summary of processed logs.

### Log Format
YYYY-MM-DD HH:MM:SS username IP STATUS

Example:
2026-12-30 11:15:00 Hamza 192.168.1.60 FAILED

### Files
- `generate_logs.py` — Generates synthetic authentication logs.
- `logsentry.py` — Parses and analyzes the logs.
- `generated_auth.log` — Generated authentication dataset.

### How to Run
1. Install Python 3.
2. Run `python generate_logs.py` to create the dataset.
3. Run `python logsentry.py` to analyze it.

### Sample Results
Successful Logins: 18
Failed Logins: 32
Invalid Logs: 2
Total Lines: 52

Results may change when the random logs are regenerated. The two invalid entries in this example were added manually for testing.

### Upcoming Features
- Brute-force detection using time windows.
- Additional log format support.
- CSV/JSON reporting.
