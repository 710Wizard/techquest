#!/bin/bash
out=$(python3 /root/report.py 2>/dev/null)
echo "$out" | grep -q "203.0.113.5 5" && echo "$out" | grep -q "198.51.100.7 3" && ! echo "$out" | grep -q "192.0.2.44"
