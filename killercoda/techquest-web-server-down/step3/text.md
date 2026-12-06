# 403 Forbidden

The web server is up but answers **403**. Check the error log and the file permissions:

```
tail -5 /var/log/nginx/error.log
ls -l /var/www/html/
```{{exec}}

nginx runs as the user **www-data** and must be able to read the file. Give the file sensible permissions (owner read/write, everyone else read):

```
chmod 644 /var/www/html/index.html
curl -s http://localhost
```{{exec}}
