# Write the incident note

Good incident notes help the next person. Write at least **four lines** to `/root/incident.txt` covering: symptom, causes, fix, and how to prevent it.

```
cat > /root/incident.txt <<'NOTE'
Symptom: intranet down (nginx stopped).
Causes: typo "lisen" in the site config; index.html had permissions 000 (403).
Fix: corrected config (nginx -t OK), restarted nginx, chmod 644 index.html.
Prevent: always run nginx -t before reloading; use change control for config edits.
NOTE
```
