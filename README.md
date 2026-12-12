# Log Analyzer

Two scripts that parse Linux auth logs and summarize failed SSH login attempts.

## What's in here

**analyze_logs.sh**: a Bash script that pulls the failed SSH logins out of an auth log, counts them by source IP and flags any IP with more than 5 failed attempts.

**log_report.py**: a Python script that prints a more detailed report:
- Top source IPs, sorted by failed attempts
- Attempts by hour of day, as a small text bar chart
- Most targeted usernames
- Summary counts

**sample_auth.log**: a synthetic auth log for testing (not from a real server). About 100 lines mixing failed and successful logins, a few repeat-offender IPs and a range of targeted usernames.

## How to run

Bash script:
```bash
chmod +x analyze_logs.sh
./analyze_logs.sh sample_auth.log
```

Python report:
```bash
python3 log_report.py sample_auth.log
```

Both scripts use `sample_auth.log` if no file is given. They also work on a real log:
```bash
./analyze_logs.sh /var/log/auth.log
python3 log_report.py /var/log/auth.log
```

## Why it's useful

- Failed SSH logins are recorded in `/var/log/auth.log` on most Debian/Ubuntu systems.
- IPs with many failed attempts are candidates for firewall blocks or fail2ban rules.
- Automated attacks tend to arrive at all hours, so the hour-of-day chart helps separate them from normal logins.

## Requirements

- Bash (for analyze_logs.sh)
- Python 3 (for log_report.py)
- No external packages
