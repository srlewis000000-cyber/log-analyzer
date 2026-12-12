# Log Analyzer

A couple scripts I wrote for parsing Linux auth logs and looking at failed SSH login attempts. I got curious about this after learning about brute force attacks in my CIS class and wanted to see what real log analysis looks like.

## What's in here

**analyze_logs.sh** - Bash script that greps through an auth log, pulls out all the failed SSH logins, counts them by source IP, and flags anyone who tried more than 5 times. Pretty straightforward but it does the job.

**log_report.py** - Python script that does a more detailed analysis. Reads the log and generates a report with:
- Top source IPs (sorted by number of failed attempts)
- Time of day distribution (little bar chart showing which hours had the most attempts)
- Most targeted usernames
- Summary stats

**sample_auth.log** - A fake auth log I made up for testing. It's not from a real server, I just wrote it to look realistic so I could test the scripts. Has about 100 lines with a mix of failed and successful logins, a few IPs that are obvious repeat offenders, and different usernames being targeted.

## How to run

For the bash script:
```bash
chmod +x analyze_logs.sh
./analyze_logs.sh sample_auth.log
```

For the Python report:
```bash
python3 log_report.py sample_auth.log
```

Both scripts default to `sample_auth.log` if you don't pass a filename.

You can also point them at a real auth log if you have one:
```bash
./analyze_logs.sh /var/log/auth.log
python3 log_report.py /var/log/auth.log
```

## What I learned

- Failed SSH logins show up in `/var/log/auth.log` on most Linux systems
- Brute force attempts are way more common than I thought. Even on a home server you'd probably see random IPs trying root/admin/test passwords constantly
- The "repeat offender" IPs in real life would be good candidates for firewall blocking or fail2ban rules
- grep and regex go a long way for log analysis, you don't always need fancy tools
- The time of day pattern is interesting because automated attacks tend to hit at all hours, while real users log in during business hours

## Requirements

- Bash (for analyze_logs.sh)
- Python 3 (for log_report.py)
- No external packages needed, just standard library stuff
