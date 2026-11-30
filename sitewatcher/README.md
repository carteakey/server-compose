# SiteWatcher

[SiteWatcher](https://github.com/NikKurkov/sitewatcher) monitors website
availability, response times, TLS certificates and domain registration expiry.
It provides public status pages and optional Telegram alerts.

From this directory, start the stack and create the owner account:

```sh
docker compose up -d --wait
docker compose exec web sitewatcher setup
```

Open http://localhost:18080 and sign in. Set `SITEWATCHER_PORT` to use a
different port. The web service binds to loopback by default. For remote access,
see the [upstream reverse proxy instructions](https://github.com/NikKurkov/sitewatcher/blob/main/docs/usage.en.md).

The web service and worker share the `sitewatcher-data` volume. Keep that
volume to retain settings and monitoring history when replacing the containers.
