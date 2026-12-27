# Panel SOCKS5 / HTTP generation — deployed

Entry: https://gaozy.tech/xui/qinglian/manage/nodes . Use the new **生成代理 / 独立节点** card. New SOCKS5 (TCP, username/password mandatory) and HTTP (authenticated, HTTPS CONNECT) join the original five export protocols. The panel selects an existing enabled consenting account, quota in MiB and a remark, then exposes masked credentials, a copyable URI and JSON download. It can also retrieve active export profiles from the node list.

Production source `3c76ef1`, maintenance branch `codex/qinglian-panel-forward-proxies`. The deleted previous maintenance branch was recovered from exact `3db35096539a0a4b0f32955263c483f25ff8bee0`; the old handoff branch `a33f92b` is not a current deployment baseline. Preserve all current domain routes when maintaining this branch.

## Completed verification

- Local full controller/web Go race suite passed, including new owner/session, same-origin/HTTPS, App impersonation rejection, prior consent, immutable idempotency, quota, active-only credential retrieval and non-secret node listing checks. Profiles have no anonymous auth or SOCKS UDP listener, and do not disguise plaintext transport as TLS.
- Existing native integration expanded to seven protocols: actual data transfer, accounting, permanent domain capture, exhaustion and expiry checks passed. New native tests additionally passed anonymous/wrong-password rejection, HTTPS CONNECT with a validated fixture CA, revocation and the production private-network ACL. HTTP access logs required URL-authority parsing; the new parser stores only a hostname and discards URL credentials, path and query. A malformed URL does not fail the history service.
- Chromium panel test passed actual form selection, generation/pending polling, a lost-response retry with the same allocation key, password masking, JSON download, both new protocols, credential re-opening/revocation and 390/768px containment. It waits for closed Ant popovers to finish hiding before measuring layout. Uses only synthetic credentials and local assets.
- Full production workflow **51959023300** passed preflight, all Go/native/browser checks, build and deployment. The public source variant also passed its complete controller/web Go race suite locally.
- Deployment tested the real HTTPS panel owner login and API boundaries, then created one explicitly consenting synthetic account and two 1MiB exports. Same-request retries allocated exactly two nodes/2MiB. From the GitHub runner, both public proxy ports rejected anonymous and wrong credentials, correctly tunneled HTTPS to the existing `/tgweb/healthz`, and could not reach loopback management through the proxy. The synthetic workers were revoked/stopped and all their account/history/session rows removed.
- Original private config hashes, existing account credentials/flags, all inbound parameters and nondecreasing traffic counters were checked. Original root, `/panel`, `/music`, `/dsh`, `/tgweb` routes and both private-CA App API ports passed. Unrelated service identities were preserved. Only x-ui and the account export supervisor were restarted; no node/account/CA configuration or client release was published.

The new panel and daemon were backed up before replacement, with online SQLite snapshots and root-private configuration in `/root/qinglian-forward-proxies-6r5wnkcr`. Automatic rollback replaces the two programs and cleans only the synthetic account; it does not overwrite the current database with stale counters. Deployment logs contain aggregate results, never live proxy credentials, admin passwords or session tokens.

## Limits and next maintenance

SOCKS5/HTTP proxy transport is plaintext and not a generic Cloudflare CDN transport. Keep the UI warning and strong per-node auth. HTTP CONNECT still validates the destination website's TLS. SOCKS UDP is intentionally disabled. Public runner connectivity is not a China Mobile or Windows on-device acceptance claim.

Allocation remains 256GiB/week per API account, seven days per export, no refund on revoke, original capacity limits, real flow accounting and explicit permanent-domain consent. New protocols are panel/API exports; no new App main-connection protocol or client version is claimed. Old encrypted exports retain strict TLS/CA settings.

Maintenance workflow: `.github/workflows/qinglian-forward-proxy.yml`. Push only reads the server; manual `verify` checks the complete feature and `deploy` publishes only after those gates. Before another deployment, scan the current binary/engine SHA256 and update `OLD_XUI`/`OLD_ENGINE`; never remove those guards. Generic code and safe tests/docs are mirrored to the public `qinglian-vpn` repository, excluding production SSH/deployment helpers and host pins. Usage: `server/FORWARD_PROXIES.md`.

## Account limit management and sidebar update

Production `4eebc3d`, public `30dc22e`, complete workflow **52053304910** passed. Owner-only HTTPS endpoint `POST api-users/:id/export-quota` stores a per-account weekly override and a transactional audit trail. Zero blocks new exports, reset removes the override, remaining allocation is clamped to zero below spent allocation; node totals, expiry and traffic are preserved. The week boundary does not discard the override. Quota updates serialize with export allocation.

The dedicated `/xui/qinglian/manage/proxies` route is in the root x-ui sidebar; generation moved out of the nodes section. New Go management tests and Chromium edit/reset interactions passed along with the complete existing suite. Live verification on a synthetic consenting account exercised a 2MiB cap, rejected a third 1MiB allocation, reduced the cap below allocated amount, increased it and reset the default. The existing proxy transports remained valid, and temporary accounts, workers, limit/audit rows were removed. Original-account/counter/config/route checks passed. Root-private backup `/root/qinglian-forward-proxies-mxo7os_x`.
