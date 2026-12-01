---
title: Move the VPS edge out of the 43logistics project into a neutral /opt/edge
type: chore
status: in_implementation
branch: chore/l00c-neutral-vps-edge
implementation_pr: https://github.com/Dienvm/43logistics.vn/pull/119
owner_repo: both
roadmap: L-00c
priority: must-have
blocked_by_questions: [Q-15]
updated: 2026-12-01
---

## Chore: Move the VPS edge out of the 43logistics project into a neutral /opt/edge

### Problem Statement

Roadmap row: `docs/context/10-roadmap.md` **L-00c Shared VPS edge** (ADR 0015).

`logistics-caddy-1`, a service of this app's Compose project, owns ports 80/443 on the VPS and serves 43logistics.vn, quanly, inbox, avlogistics.vn and gtlogistics.vn. A separate project (traspa.vn, its own repo and Linux user) will be deployed on the same VPS. Only one process can own 80/443, so the edge must belong to neither project. The owner's task brief (2026-12-01) fixes the target layout; this spec records it as acceptance criteria.

### Scope

**App repo (`projects/43logistics.vn`, one PR):**

1. `compose.yaml`: no `caddy` service, no `caddy-data`/`caddy-config` volumes; external network `edge`; `app`, `app-av`, `app-gt` on `default` + `edge` with aliases `logistics-app`, `logistics-app-av`, `logistics-app-gt`.
2. `deploy/chatwoot/compose.chatwoot.yaml`: `chatwoot-web` also on `edge` as `logistics-chatwoot-web`.
3. `deploy/Caddyfile` → `deploy/edge-site.caddy`: site blocks only, literal hostnames, snippet `crawler_log_43`, edge aliases as upstreams. Keeps the 301s, `request_body` limits, `respond /api/revalidate* 404`, the inbox `noindex` header and the crawler log.
4. `deploy/deploy-remote.sh`: installs the site file into `/opt/edge/sites/43logistics.caddy`, validates, reloads, restores on failure; probes from `edge-caddy-1`; known-good/rollback logic kept.
5. `.github/workflows/deploy.yml`, `deploy/deploy-from-mac.sh`, `deploy/crawler-report.sh`, `deploy/chatwoot/watchdog.sh`: new file list and container names; the workflow refuses rollback to a pre-edge release.
6. `deploy/refresh-cloudflare-ips.sh`: writes only `harden-host.sh` here.
7. `deploy/README.md` §10: the edge split, paths, quanly subnet rule, origin-lock warning.

**Edge bundle (`projects/vps-edge`, new local repo, no remote yet):** `compose.yaml`, `Caddyfile`, `cloudflare-ips.txt`, `refresh-cloudflare-ips.sh`, `README.md` (tenant rules + cutover runbook).

**Context repo:** ADR 0015, this spec, roadmap L-00c, AGENTS.md §2/§3 rows, `.gitignore` for `projects/vps-edge/`.

Out of scope: DNS, Cloudflare settings, anything in the traspa.vn project, running anything on the VPS.

### Acceptance Criteria

- **AC-01** `docker compose config -q` passes for `compose.yaml` and `compose.chatwoot.yaml`; neither defines a service publishing host ports.
- **AC-02** The edge Caddyfile plus `edge-site.caddy` as `sites/43logistics.caddy` gives `Valid configuration` in `caddy:2.10-alpine`, with only that site file, and also with a second sample project file.
- **AC-03** The adapted edge config dials only `logistics-app:3000`, `logistics-app-av:3000`, `logistics-app-gt:3000`, `logistics-chatwoot-web:3000` and `host.docker.internal:3000`.
- **AC-04** `deploy-remote.sh` refuses to deploy, changing nothing, without the `edge` network, a running `edge-caddy-1`, or a writable `sites/43logistics.caddy`. A site file that doesn't validate is written back to the previous content and fails the deploy before `compose up`.
- **AC-05** A rollback dispatch to a SHA whose tree has no `deploy/edge-site.caddy` (or still has a `caddy` service) fails in the workflow before SSH.
- **AC-06** `refresh-cloudflare-ips.sh --check` passes in both repos, and the edge's `trusted_proxies` line equals the one in production today.
- **AC-07** After the owner's cutover (runbook step 5): all five hosts answer 200/302 over HTTPS; `www` and `http` answer one 301 to the HTTPS apex; `/api/revalidate` is 404 at the edge; the inbox `/cable` WebSocket upgrades (101); MS-05 cross-site revalidation still works (an admin save of a shared route shows on AV and GT).
- **AC-08** After this release is deployed, the deploy log shows the edge site file step and the internal probes through `edge-caddy-1`.

### Manual Verification Plan

- AC-01…AC-06: local, before the PR (Docker on the Mac): compose config, `caddy validate` (both layouts), `caddy adapt` dial list, a smoke run of `install_edge_site`/`check_edge` against a throwaway Caddy container (good file, unchanged file, broken file restored, missing network refused), `--check` in both repos, `shellcheck`, `pnpm lint`.
- AC-07, AC-08: on the VPS, by the human admin, following `vps-edge/README.md` steps 5–6; output recorded in the PR.

### Risks

- A deploy from the old code between cutover and this release would start the old Caddy (runbook: freeze deploys in that window).
- Containers attached by `docker network connect` lose `edge` if recreated with the old compose files before step 6.
- `traspa` in the `docker` group is root-equivalent (ADR 0015 Consequences).
