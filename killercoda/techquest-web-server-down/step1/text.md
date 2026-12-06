# Gather evidence

```
systemctl status nginx --no-pager
nginx -t
```{{exec}}

`nginx -t` tests the configuration and shows the **file and line** with the problem. Open that file and fix the typo:

```
nano /etc/nginx/sites-available/default
```

Run `nginx -t` again until it says **syntax is ok** and **test is successful**.
