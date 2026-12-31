# LogSentry

**Brute-Force Login Detector**  
*SkillMe Cybersecurity Internship — Week 1: Reading and Parsing Log Files*

LogSentry is a Python-based security learning project that processes synthetic authentication logs, extracts structured login events, validates malformed entries, and produces an accurate authentication summary. Week 1 establishes the log-parsing foundation for the detection and reporting features planned in later weeks.

**Status:** Week 1 code validated · **Language:** Python 3.9+ · **Dependencies:** Python standard library only

## Internship

This project was built during the remote [cybersecurity internship](https://www.skill-me-intern.in/internships/cybersecurity?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe cybersecurity internship](https://img.shields.io/static/v1?label=SkillMe&message=cybersecurity%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=4582)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=4582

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

## Annotated Visual Walkthrough

These three color-annotated illustrations highlight the actual Week 1 log dataset, the original Python parser structure, and the verified terminal output. They are **explanatory diagrams**, not exact unmodified IDE screenshots; use the linked source files as the authoritative code and raw evidence.

### 1. Synthetic authentication logs and malformed inputs

![Annotated sample authentication log showing five consecutive failed attempts by Hamza and two invalid log records](docs/week1-authentication-logs.svg)

The fixed [sample dataset](sample_auth.log) contains a 5-attempt controlled failure sequence from `192.168.1.60` over 80 seconds, followed by a missing-fields record and an unsupported-status record. **This is test data, not an automatically generated brute-force alert.**

### 2. Regex parser, field checks, and structured records

![Annotated LogSentry Python parser illustrating regex named groups, malformed-log checks, and dictionary storage](docs/week1-regex-parser.svg)

The actual [Python implementation](logsentry.py) retains the original straightforward `with open()` / `for` loop, adding only Regex extraction and a list of dictionaries for the internship requirements.

### 3. Executed parser and verified summary

![Annotated terminal run showing 18 successful, 32 failed, 2 invalid, and 52 total authentication log lines](docs/week1-execution-results.svg)

The parser reports **18 successful**, **32 failed**, and **2 invalid** records out of **52 lines**, and completes normally. The original, unannotated [terminal summary screenshot](docs/week1-summary.png) remains available for reference.

## What Was Implemented

1. **Synthetic log generation:** `generate_logs.py` creates 45 randomized login events and 5 controlled failed attempts, using private IPv4 addresses and 20-second timestamp intervals.
2. **File reading:** The original straightforward `with open(...)` and `for log in file` loop reads the file line by line. No classes or functions are needed for Week 1.
3. **Field extraction with regular expressions:** A small compiled regex with **named groups** extracts the timestamp, username, IP and login status. The existing `parts = log.split()` and length check are retained.
4. **Structured records:** Each validated line is appended to the `parsed_logs` **list of dictionaries**. Timestamps are converted into Python `datetime` objects using the original `strptime()` logic.
5. **Input validation and error handling:** The original `if`, `try/except` and `continue` blocks skip missing or extra fields, lines that do not match the regex, invalid timestamps, and unsupported login statuses. IP addresses follow the expected dotted-quad text pattern; full network/IP validation is outside this Week 1 implementation.
6. **Authentication summary:** The parser prints valid events and reports successful, failed, invalid, and total line counts.
7. **Verification and documentation:** The committed sample file includes valid and intentionally invalid records, and the screenshot above shows an actual terminal execution of this minimally updated parser.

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

## Implementation Approach

The parser deliberately follows the original step-by-step student implementation rather than a full refactor: initialize counters, open the file, use one `for` loop, validate each line, extract the four fields, increment counters and print the final summary. **Only the assignment-required Regex and list-of-dictionaries storage were added**, along with an easy-to-switch input filename for the fixed sample. The log generator remains unchanged.

## Project Structure

```text
LogSentry/
├── README.md                 # Project guide and Week 1 evidence
├── logsentry.py              # Original simple loop + Regex + dictionaries + summary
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

The original implementation deliberately keeps the input filename as a simple variable near the top of `logsentry.py`:

```python
log_file = "sample_auth.log"
```

To analyze newly generated logs, change that single value to `"generated_auth.log"` and run `python logsentry.py` again. Change it back to `"sample_auth.log"` when demonstrating the fixed verification dataset. This keeps the code easy to understand without introducing a command-line framework.

The generated file normally contains no malformed test entries. It is separate from the committed `sample_auth.log` so the original 52-line verification dataset remains reproducible.

## Validation and Test Cases

| Test case | Expected behavior | Included in `sample_auth.log` |
| --- | --- | --- |
| Valid `SUCCESS` entry | Parse and count as successful | Yes |
| Valid `FAILED` entry | Parse and count as failed | Yes |
| Missing fields | Print a skip reason; increment invalid count | Yes — line 51 |
| Unsupported status (`UNKNOWN`) | Print a skip reason; increment invalid count | Yes — line 52 |
| Invalid date/time (e.g., month `13`) | Skip without crashing | Supported by parser |
| Non-matching IP text format | Skip without crashing | Supported by regex |

**Manual count check:** `18 successful + 32 failed = 50 valid`, and `50 valid + 2 invalid = 52 total lines`. The normal counter logic and console summary are preserved from the original student-written script.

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
