#!/bin/bash
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq && apt-get install -y -qq nginx >/dev/null
echo '<h1>TechQuest Intranet</h1>' > /var/www/html/index.html
sed -i 's/listen 80 default_server;/lisen 80 default_server;/' /etc/nginx/sites-available/default
chmod 000 /var/www/html/index.html
systemctl stop nginx
touch /tmp/tq-ready
