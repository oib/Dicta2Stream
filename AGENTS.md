# Agent Notes

- Run tests with `./venv/bin/python -m pytest -q` from `/var/www/dicta2stream`.
- Production is served through `webapps-unified.service` on port 8099; restart it with `systemctl restart webapps-unified.service` after backend changes.
- Use `D2S_DATABASE_URL` for this app's database configuration. The unified dispatcher hosts multiple apps in one process, so a generic `DATABASE_URL` can belong to another app.
