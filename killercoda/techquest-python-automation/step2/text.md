# Save a CSV report

Change the script so it also writes `/root/report.csv` with the header `ip,failures` and one row per IP with 3+ failures. Use Python's `csv` module.

```
import csv
with open("/root/report.csv", "w", newline="") as out:
    w = csv.writer(out)
    w.writerow(["ip", "failures"])
    # ... one row per IP
```

Run it and check: `cat /root/report.csv`
