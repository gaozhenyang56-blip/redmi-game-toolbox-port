# Personal Telegram Web K gateway

Deployed 2026-12-03: `https://gaozy.tech/tgweb/`. This is a personal deployment, not an official Telegram domain. Deployment evidence and unverified account/call features are recorded in `../verification/TGWEB_20261203.md`.

The frontend is built from upstream `morethanwords/tweb` commit `4cef169d5e1657e26440020c617f413927b50dfa` with its locked dependencies/submodules. The small patch changes the base, PWA identity and MTProto URL factory. Workers, file transports and normal clients use the same fixed local gateway. It does not decode, log or persist MTProto frames, credentials or account messages. Browser account state remains in Telegram Web's local browser storage. Source and GPL license are served as `/tgweb/source.tar.gz` and `/tgweb/LICENSE.txt`.

The gateway binds only `127.0.0.1:9187`. It accepts only Telegram's five known production DC names and their file-transfer variants, over upstream verified TLS, with fixed MTProto paths. Caller-selected hosts, IPs, query forwarding and foreign origins are rejected. Unrelated site cookies, authorization and forwarding headers are removed before connecting to Telegram. Existing x-ui HTTPS Host/SNI checks remain the entry boundary. No login QR, account data or authentication tokens should appear in public logs or screenshots.

`qinglian-tgweb.yml` runs a pinned SSH read-only preflight and builds on scoped pushes. Manual `mode=deploy` additionally publishes only after both the frontend/browser and complete x-ui overlay tests pass. Production has an exact current-binary digest guard, root-private backups, unchanged private configuration and existing-route/API checks, unrelated-service process checks and rollback on failure. It restarts only the new gateway and existing x-ui; the latter can briefly interrupt connections. No DNS, TLS policy, x-ui credentials, accounts, quotas, HY2 service or other project is changed.

## Validation boundaries

Unauthenticated browser integration must render an actual Telegram-generated login QR, receive MTProto WebSocket responses, register a `/tgweb/` Service Worker and load the required assets. No account is logged in by CI. A QR is a functional transport test, not proof of sending/receiving messages, large files, push notifications or calls.

Audio/video calls use WebRTC media paths independently of HTTP/MTProto. A reverse proxy cannot guarantee their connectivity. Calls, screen sharing, push delivery in a suspended browser, payment/third-party bot sites, user-device compatibility and network-specific behavior need separate real-device/account validation. The site's HTTPS entry does not make other blocked websites opened by mini apps reachable. Do not claim all Telegram functions verified based on a landing page or QR.

The requested `/tgweb/` path shares a browser origin with the site's other applications. Service Worker scope is limited to `/tgweb/`, but IndexedDB/localStorage are origin scoped. A dedicated subdomain with its own TLS boundary is preferable for login isolation; the user explicitly requires the address bar to remain `gaozy.tech/tgweb`, so do not redirect to a subdomain. Do not imply path isolation provides origin isolation.

## Local checks

Use the real Go SDK (the Cloud image's `/usr/bin/go` is not the SDK):

```sh
/workspace/tooling/go/bin/go -C qinglian/tgweb test ./...
```

The optional Chromium integration receives `TGWEB_WEB` (packaged web root) and `TGWEB_TWEB` (pinned upstream checkout with Playwright installed). It pins the exact test TLS public key **only** for the loopback CI server; the deployed gateway never disables upstream certificate verification.

The independent public browser check uses installed Chromium and Python Playwright, preserves inherited proxy settings and strict normal TLS. It does not log in or print QR data:

```sh
TGWEB_LONG_CHECK=1 python3 qinglian/tgweb/public_browser_check.py
```

This checks QR generation/rotation, reload, assets and Worker scope; it does not replace logged-in message/file/call acceptance.
