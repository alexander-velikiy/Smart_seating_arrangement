# Seating-arrangement-generator
AMA OEd thesis project
# Deploying on the Debian server

App runs in Docker behind nginx

## 1. App

```
git clone <repo> /opt/seating && cd /opt/seating
cp .env.example .env && chmod 600 .env
```

Fill in `.env` (`SECRET_KEY`, `ADMIN_INITIAL_PASSWORD`, `ALLOW_REGISTRATION`), then:

```
docker compose up -d --build
docker compose ps          # should say healthy after ~10s
curl -s http://127.0.0.1:5000/api/health
```

The app refuses to start without `SECRET_KEY`. `ADMIN_INITIAL_PASSWORD` 
## 2. nginx

```
cp deploy/seating-proxy.conf /etc/nginx/snippets/seating-proxy.conf
cp deploy/nginx-seating.conf /etc/nginx/sites-available/seating
# edit server_name in it
ln -s /etc/nginx/sites-available/seating /etc/nginx/sites-enabled/seating
nginx -t && systemctl reload nginx
```
## Notes

- Back up the volume: `docker run --rm -v seating_seating-data:/data -v $PWD:/out debian:stable-slim tar czf /out/seating-data.tgz -C /data .`
  (volume name is `<folder>_seating-data`, check `docker volume ls`).
- Update: `git pull && docker compose up -d --build`.
- Logs: `docker compose logs -f seating`.