# TechQuest scenarios for Killercoda

Real-machine labs for the TechQuest Lab (`/lab/` on the TechQuest site). Each folder is one Killercoda scenario.

| Scenario | What the learner does |
|---|---|
| techquest-linux-first-day | Users, groups, setgid shared folder, disk usage, services |
| techquest-web-server-down | Fix a broken nginx (config typo + 403 permissions) and write an incident note |
| techquest-python-automation | Parse an auth log in Python, write a CSV report, schedule with cron |
| techquest-pentest-juice-shop | Legal pentest of OWASP Juice Shop on the learner's own machine |

## Connect to Killercoda (one time)
Killercoda reads scenarios from the top level of a GitHub repository, so they need their own repo: create a new empty GitHub repo called `techquest-killercoda` and copy the four folders above into its root.
1. Sign in at https://killercoda.com with GitHub, open **Creator → Repository**.
2. Enter the repository and branch `main`.
3. Copy the **Deploy Key** into GitHub: repo **Settings → Deploy keys → Add** (read-only).
4. Copy the **Webhook** URL and secret into GitHub: **Settings → Webhooks → Add**, content type `application/json`.
5. Push any change; the scenarios appear under **Creator → Scenarios**.
6. In the main TechQuest repo, set `KC_BASE` in `web/lab/index.html` to the start of your scenario links, for example `https://killercoda.com/YOUR-NAME/scenario/`, so the Lab page links to them and marks them FREE.
