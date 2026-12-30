# LogSentry

**Brute-Force Login Detector**  
*SkillMe Cybersecurity Internship — Week 1: Reading and Parsing Log Files*

LogSentry is a Python-based security learning project that processes synthetic authentication logs, extracts structured login events, validates malformed entries, and produces an accurate authentication summary. Week 1 establishes the log-parsing foundation for the detection and reporting features planned in later weeks.

**Status:** Week 1 implementation and local verification complete · **Language:** Python 3.9+ · **Dependencies:** Python standard library only

## Week 1 — Results

![Terminal screenshot showing the verified LogSentry Week 1 summary](docs/week1-summary.png)

The committed `sample_auth.log` contains **52 lines**: 50 valid authentication events and 2 deliberately malformed test entries. The verified summary is:

```text
===== LogSentry Summary =====
Successful Logins: 18
Failed Logins: 32
Invalid Logs: 2
Total Lines: 52
```

These counts were checked against the included sample dataset. Re-running the random generator produces a new dataset, so its success/failure totals can change.

## What Was Implemented

1. **Synthetic log generation:** `generate_logs.py` creates 45 randomized login events and 5 controlled failed attempts, using private IPv4 addresses and 20-second timestamp intervals.
2. **File reading:** `logsentry.py` opens a log file safely with `with open(...)` and processes it line by line.
3. **Field extraction with regular expressions:** A compiled regex with **named capture groups** extracts `timestamp`, `username`, `ip`, and `status` from each record.
4. **Structured records:** Each valid event is added to an in-memory **list of dictionaries** with those four fields. Timestamps are converted into Python `datetime` objects for future time-window analysis.
5. **Input validation and error handling:** The parser rejects malformed lines, invalid timestamps, invalid IPv4 addresses, and unsupported login statuses, while counting and skipping each invalid line instead of crashing.
6. **Authentication summary:** The parser prints valid events and reports successful, failed, invalid, and total line counts.
7. **Verification and documentation:** The committed sample file includes both valid and intentionally invalid cases; the summary screenshot above was captured from a real execution of the parser.

### Supported authentication log format

```text
YYYY-MM-DD HH:MM:SS username IPv4 SUCCESS|FAILED
```

For example:

```text
2026-12-30 11:00:00 michael 192.168.1.12 SUCCESS
2026-12-30 11:15:00 Hamza 192.168.1.60 FAILED
```

Each valid record is represented internally as a dictionary equivalent to:

```python
{
    "timestamp": datetime.datetime(2026, 12, 30, 11, 15, 0),
    "username": "Hamza",
    "ip": "192.168.1.60",
    "status": "FAILED",
}
```

## Project Structure

```text
LogSentry/
├── README.md                 # Project guide and Week 1 evidence
├── logsentry.py              # Regex-based parser, validation and summary
├── generate_logs.py          # Synthetic log generator
├── sample_auth.log           # Fixed 52-line dataset used for verification
├── generated_auth.log        # Generator output / additional test dataset
├── docs/
│   └── week1-summary.png    # Screenshot from the verified parser run
└── .gitignore                # Excludes virtual environments and local files
```

## Getting Started

**Requirements:** Python 3.9 or newer. No third-party packages or API keys are required.

```bash
git clone https://github.com/johnarmany/LogSentry.git
cd LogSentry
```

### 1. Analyze the included sample logs

```bash
python logsentry.py
```

By default, the parser reads `sample_auth.log` from the project directory. It prints the valid entries, reports the invalid lines that were skipped, and displays the summary shown above.

### 2. Generate a fresh dataset (optional)

```bash
python generate_logs.py
```

This writes **50 synthetic login events** to `generated_auth.log`, **overwriting that file**. The generated dataset consists of 45 randomized events plus five consecutive failed attempts from user `Hamza` at `192.168.1.60` between `11:15:00` and `11:16:20` (an 80-second span).

Analyze the fresh dataset with the optional command-line file argument:

```bash
python logsentry.py generated_auth.log
```

The generated file normally contains no malformed test entries. It is separate from the fixed, committed `sample_auth.log`, so the Week 1 verification sample remains reproducible.

## Validation and Test Cases

| Test case | Expected behavior | Included in `sample_auth.log` |
| --- | --- | --- |
| Valid `SUCCESS` entry | Parse and count as successful | Yes |
| Valid `FAILED` entry | Parse and count as failed | Yes |
| Missing fields | Print a skip reason; increment invalid count | Yes — line 51 |
| Unsupported status (`UNKNOWN`) | Print a skip reason; increment invalid count | Yes — line 52 |
| Invalid date/time (e.g., month `13`) | Skip without crashing | Supported by parser |
| Invalid IPv4 address | Skip without crashing | Supported by parser |

**Manual count check:** `18 successful + 32 failed = 50 valid`, and `50 valid + 2 invalid = 52 total lines`.

## Ethical and Legal Use

> Scanning, attacking, or testing systems that you do not own or do not have explicit written permission to test may be illegal. LogSentry uses **only synthetic, locally generated sample logs**, made-up usernames, and private IPv4 addresses. Do not upload real passwords, credentials, or sensitive production authentication logs to this repository.

This project is intended for authorized cybersecurity training, defensive log analysis, and demonstration purposes only.

## Roadmap

| Week | Focus | Status |
| --- | --- | --- |
| 1 | Reading and parsing authentication logs | **Implemented and verified** |
| 2 | Detecting repeated failed logins within a configurable time window | Planned |
| 3 | Additional log formats and CSV/JSON alert reports | Planned |
| 4 | Dashboard and incident summary | Planned |

**Scope note:** The five `Hamza` failures are a **test scenario**, not an automatically detected alert. Brute-force detection belongs to Week 2 and is not claimed as a Week 1 feature.

## SkillMe Submission Checklist

- [x] `sample_auth.log` with at least 50 lines
- [x] `logsentry.py` that uses regex to extract the required fields
- [x] Parsed events stored as dictionaries in a list
- [x] Success/failure/total summary and invalid-line handling
- [x] Legal and ethical statement
- [x] Screenshot of the summary
- [x] Code and README on GitHub
- [ ] Publish a LinkedIn demonstration post tagging **@SkillMe** (30–60-second video or 2–3 screenshots)
- [ ] Submit the published LinkedIn post URL through the **SkillMe Student Dashboard**

The final two steps are external submission actions and are not completed by committing code to GitHub.

---

**Author:** [John Ayman](https://github.com/johnarmany) · **Internship:** SkillMe · **Project:** LogSentry
