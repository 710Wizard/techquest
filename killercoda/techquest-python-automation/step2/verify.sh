#!/bin/bash
[ -f /root/report.csv ] && head -1 /root/report.csv | grep -qx "ip,failures" && grep -q "^203.0.113.5,5" /root/report.csv && grep -q "^198.51.100.7,3" /root/report.csv
