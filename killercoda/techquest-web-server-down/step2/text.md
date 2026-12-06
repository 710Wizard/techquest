# Start the service

```
systemctl restart nginx
systemctl is-active nginx
curl -sI http://localhost | head -1
```{{exec}}

The service runs now, but look at the HTTP status code. Is it **200 OK**?
