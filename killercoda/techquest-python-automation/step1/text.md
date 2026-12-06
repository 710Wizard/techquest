# Find IPs with 3 or more failed logins

Create `/root/report.py` that prints one line per IP with **3 or more** failures, like `203.0.113.5 5`.

```
cat > /root/report.py <<'PY'
from collections import Counter

counts = Counter()
with open("/var/log/tq-auth.log") as f:
    for line in f:
        if "Failed password" in line:
            words = line.split()
            ip = words[words.index("from") + 1]
            counts[ip] += 1

for ip, n in counts.most_common():
    if n >= 3:
        print(ip, n)
PY
python3 /root/report.py
```{{exec}}

Read the code: can you explain each line? Try changing the threshold.
