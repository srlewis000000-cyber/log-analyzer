#!/usr/bin/env python3
"""
log_report.py - reads an auth log and prints a summary report
shows top IPs, time distribution, and targeted usernames
"""

import re
import sys
from collections import Counter

def parse_failed_logins(filename):
    """Pull out all the failed password lines and return a list of dicts"""
    entries = []
    # match lines like: Dec 11 03:22:15 myserver sshd[12345]: Failed password for root from 10.0.0.50 port 22 ssh2
    pattern = re.compile(
        r'(\w+ \d+ \d+:\d+:\d+) \S+ sshd\[\d+\]: Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+)'
    )
    
    with open(filename, 'r') as f:
        for line in f:
            match = pattern.search(line)
            if match:
                timestamp_str = match.group(1)
                username = match.group(2)
                ip = match.group(3)
                
                # just grab the hour for time-of-day stuff
                # this is kinda rough but works for what we need
                hour_match = re.search(r'(\d+):\d+:\d+', timestamp_str)
                hour = int(hour_match.group(1)) if hour_match else 0
                
                entries.append({
                    'timestamp': timestamp_str,
                    'hour': hour,
                    'username': username,
                    'ip': ip
                })
    
    return entries


def print_report(entries):
    """Print out the whole report"""
    
    print("=" * 50)
    print("  LOG ANALYSIS REPORT")
    print("=" * 50)
    print()
    print(f"Total failed SSH login attempts: {len(entries)}")
    print()
    
    # top IPs
    ip_counts = Counter(e['ip'] for e in entries)
    print("--- Top 10 Source IPs ---")
    print()
    print(f"  {'IP ADDRESS':<20} {'COUNT':>6}")
    print(f"  {'-'*20} {'-'*6}")
    for ip, count in ip_counts.most_common(10):
        flag = " <<<" if count > 5 else ""
        print(f"  {ip:<20} {count:>6}{flag}")
    print()
    
    # time of day distribution
    hour_counts = Counter(e['hour'] for e in entries)
    print("--- Time of Day Distribution ---")
    print()
    # fill in zeros for hours with no attempts
    max_count = max(hour_counts.values()) if hour_counts else 1
    for h in range(24):
        c = hour_counts.get(h, 0)
        # simple bar chart with # characters
        bar_len = int((c / max_count) * 30) if max_count > 0 else 0
        bar = "#" * bar_len
        print(f"  {h:02d}:00  {c:>3}  {bar}")
    print()
    
    # targeted usernames
    user_counts = Counter(e['username'] for e in entries)
    print("--- Most Targeted Usernames ---")
    print()
    print(f"  {'USERNAME':<20} {'COUNT':>6}")
    print(f"  {'-'*20} {'-'*6}")
    for user, count in user_counts.most_common(10):
        print(f"  {user:<20} {count:>6}")
    print()
    
    # quick summary at the bottom
    unique_ips = len(ip_counts)
    unique_users = len(user_counts)
    repeat_offenders = sum(1 for c in ip_counts.values() if c > 5)
    print("--- Summary ---")
    print(f"  Unique source IPs:    {unique_ips}")
    print(f"  Unique usernames:     {unique_users}")
    print(f"  Repeat offenders:     {repeat_offenders} (IPs with >5 attempts)")
    print()


def main():
    if len(sys.argv) < 2:
        filename = "sample_auth.log"
        print(f"No file specified, using default: {filename}")
        print()
    else:
        filename = sys.argv[1]
    
    try:
        entries = parse_failed_logins(filename)
    except FileNotFoundError:
        print(f"Error: could not find '{filename}'")
        print("Usage: python log_report.py [logfile]")
        sys.exit(1)
    
    if not entries:
        print("No failed login attempts found in the log file.")
        sys.exit(0)
    
    print_report(entries)


if __name__ == "__main__":
    main()
