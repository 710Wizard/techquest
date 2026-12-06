# Ticket 4: install a web server

Install **nginx**, start it, and make sure it starts automatically after a reboot.

```
apt-get update -qq && apt-get install -y nginx
systemctl enable --now nginx
systemctl status nginx --no-pager
curl -sI http://localhost | head -1
```{{exec}}

`enable --now` does two things at once: enable at boot and start now.
