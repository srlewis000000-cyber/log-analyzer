#!/bin/bash
# analyze_logs.sh - pull out failed SSH logins and count them by IP

LOGFILE="${1:-sample_auth.log}"

if [ ! -f "$LOGFILE" ]; then
    echo "Error: file '$LOGFILE' not found"
    echo "Usage: ./analyze_logs.sh [logfile]"
    exit 1
fi

echo "========================================"
echo "  SSH Failed Login Analysis"
echo "  Log file: $LOGFILE"
echo "========================================"
echo ""

# count total failed attempts
TOTAL=$(grep -c "Failed password" "$LOGFILE")
echo "Total failed login attempts: $TOTAL"
echo ""

# get failed attempts grouped by IP, sorted by count
echo "--- Failed attempts by source IP ---"
echo ""
printf "%-8s  %s\n" "COUNT" "IP ADDRESS"
printf "%-8s  %s\n" "-----" "----------"

grep "Failed password" "$LOGFILE" | \
    grep -oP 'from \K[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+' | \
    sort | uniq -c | sort -rn | \
    while read count ip; do
        printf "%-8s  %s\n" "$count" "$ip"
    done

echo ""

# flag repeat offenders (more than 5 failed attempts)
echo "--- Repeat offenders (>5 attempts) ---"
echo ""

FLAGGED=0
grep "Failed password" "$LOGFILE" | \
    grep -oP 'from \K[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+' | \
    sort | uniq -c | sort -rn | \
    while read count ip; do
        if [ "$count" -gt 5 ]; then
            echo "  [!] $ip - $count failed attempts (should investigate)"
            FLAGGED=1
        fi
    done

# kind of a hacky way to check if we flagged anyone since the while loop
# runs in a subshell... just check again
OFFENDER_COUNT=$(grep "Failed password" "$LOGFILE" | \
    grep -oP 'from \K[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+' | \
    sort | uniq -c | awk '$1 > 5' | wc -l)

if [ "$OFFENDER_COUNT" -eq 0 ]; then
    echo "  No repeat offenders found."
fi

echo ""
echo "--- Most targeted usernames ---"
echo ""

grep "Failed password" "$LOGFILE" | \
    grep -oP 'for (invalid user )?\K\S+' | \
    sort | uniq -c | sort -rn | head -10 | \
    while read count user; do
        printf "  %-6s  %s\n" "$count" "$user"
    done

echo ""
echo "Done."
