# Schedule it

Run the script every hour with **cron**:

```
(crontab -l 2>/dev/null; echo "0 * * * * /usr/bin/python3 /root/report.py >> /root/report.log 2>&1") | crontab -
crontab -l
```{{exec}}

The five fields are minute, hour, day of month, month and day of week. `0 * * * *` = at minute 0 of every hour.
