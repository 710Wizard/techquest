# Ticket 3: "the disk is filling up"

Monitoring says `/var/log` is growing fast. Find the **largest file in /var/log** and save its full path to `/root/answer.txt`.

```
df -h /
du -ah /var/log 2>/dev/null | sort -h | tail -5
```{{exec}}

Then, for example:

```
echo /var/log/FILENAME > /root/answer.txt
```

In real life you would now check what writes to it, and set up log rotation instead of just deleting it.
