# ADR 0015 — Neutral shared edge on the VPS

- Status: Accepted (2026-12-01)
- Amends: ADR 0008 Decision 1 (Caddy is no longer a service of this app's Compose project) · ADR 0010 (the Caddyfile's Cloudflare `trusted_proxies` block moves to the edge bundle; `harden-host.sh` keeps its own copy)
- Owner repo: both (app PR + a separate `vps-edge` repo)
- Roadmap: L-00c (new)
- Spec: `specs/chore-l00c-neutral-vps-edge.md`

## Context

- The production VPS (Hostinger, 2 vCPU, 7.7 GB RAM, no swap) runs the Compose project `logistics` (`app`, `app-av`, `app-gt`, `caddy`) from `/opt/43logistics` as user `deploy`, plus the Compose project `inbox-spike` (Chatwoot, ADR 0014) and a host PM2 app on port 3000 (`quanly.43logistics.vn`). `logistics-caddy-1` holds ports 80/443 and serves all five hostnames (and their `www`/`http` 301s), behind Cloudflare. The origin is in `--origin=public` mode.
- A second, unrelated project (traspa.vn: separate owner project and repo, Linux user `traspa`, `/opt/traspa`) will be deployed on the same VPS. Only one process can own 80/443.
- If the edge stays inside the `logistics` project, the other project depends on our deploys (each one rewrites and reloads the edge), and the reverse is also true. A broken deploy of either could take both offline.

## Decision

1. **The edge belongs to no project.** It is the Compose project `edge` in `/opt/edge` (container `edge-caddy-1`, `caddy:2.10-alpine`), from its own repo `vps-edge`. It publishes 80/443 tcp and 443/udp, maps `host.docker.internal` to the host gateway (quanly), and uses the external volumes `edge_caddy-data` and `edge_caddy-config` (certificates copied from `logistics_caddy-data`).
2. **One Caddyfile with only global options**: server timeouts, `max_header_size`, the generated Cloudflare `trusted_proxies` block and `client_ip_headers CF-Connecting-IP`, followed by `import sites/*.caddy`. root owns `/opt/edge` and `sites/`.
3. **One site file per project**, owned by that project's user: `sites/43logistics.caddy` (`deploy`), `sites/traspa.caddy` (`traspa`). A project writes only its own file, with site blocks and project-suffixed snippets (`crawler_log_43`), literal hostnames (the edge has no project env vars), never a global options block. The edge must start and validate with only `43logistics.caddy` present.
4. **One external Docker network `edge`.** Every upstream joins it with an explicit project-prefixed alias, and site files address only those aliases: `logistics-app`, `logistics-app-av`, `logistics-app-gt`, `logistics-chatwoot-web` (traspa: `traspa-app`). The apps keep `logistics_default` for their own traffic (MS-05 revalidate calls are unchanged). Other projects must not name an edge-attached Compose service `app`, `app-av`, `app-gt` or `chatwoot-web`, because Compose also registers service names as aliases on every network a service joins.
5. **This app's deploy installs its site file and reloads the edge; it never starts, stops or recreates it.** `deploy-remote.sh` writes `deploy/edge-site.caddy` into `sites/43logistics.caddy` in place, runs `caddy validate` on the whole edge config, then `caddy reload`. On failure it writes the previous content back and fails before touching the running release. Probes run from `edge-caddy-1` to `logistics-app:3000`. The deploy workflow refuses a rollback to a release from before this change.
6. **Origin lock waits for every tenant.** `harden-host.sh --origin=cloudflare` is never run until every site on the edge, including other projects', is proxied by Cloudflare.

## Consequences

- **Independence.** Either project can deploy without the other. The edge itself changes only when root edits `/opt/edge` (rare: Cloudflare ranges, timeouts).
- **Shared failure domain stays.** `caddy validate` covers every site file, so a broken file of one project blocks the other's next reload (not the running config). A duplicate hostname across files fails validation outright. Each project restores its own previous file on failure and reports a foreign one; nobody edits another project's file.
- **Docker group = root.** Reloading the edge needs `docker exec`. A `traspa` user in the `docker` group can control every container on the host, including reading our runtime secrets. That trust is the host admin's call; otherwise root reloads the edge for traspa.
- **quanly.** The edge reaches host port 3000 from the `edge` network's subnet. The existing ufw rule admits `172.16.0.0/12`; a subnet outside it needs its own allow rule (documented command).
- **Two copies of Cloudflare's ranges** (edge Caddyfile, `harden-host.sh`), each with its own `refresh-cloudflare-ips.sh`. Refresh both on the same day.
- **Crawler log** (ADR 0011) moves to `edge_caddy-data`. `deploy/crawler-report.sh` reads it from `edge-caddy-1`. Lines from before the cutover stay in the old volume until it is deleted (14 days).
- **Memory.** A 2 GB swapfile is added in the same window (the host had none). Containers that set `memswap_limit = mem_limit` (Chatwoot) still don't swap.
- **Cutover** costs a few seconds of downtime (`docker stop logistics-caddy-1` then `docker compose -p edge up -d`). Between the cutover and deploying this release, no deploy from the old code may run: it would start the old `caddy` service and fight for 80/443.

## Rollback

- **Before this app release is deployed:** `cd /opt/edge && docker compose -p edge down && docker start logistics-caddy-1`. The old container and `logistics_caddy-data` are kept until the release is deployed and verified.
- **After it:** fix forward (the deployed code expects the edge). To go back for good, a new change would restore the `caddy` service in `compose.yaml` with `edge_caddy-data` as its data volume, and stop the `edge` project in the same window.
