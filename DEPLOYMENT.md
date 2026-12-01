# Deployment handover (staging only)

## Quick start
Extract the archive. Open aqsa-release. Install Node.js 22 or newer. Run `sh deploy-check.sh`, then `npm start`. Browse http://127.0.0.1:3000 on the same computer. No npm dependencies are required.

## Server staging
Option A: run `docker compose up -d --build` from this directory on a Docker-enabled Linux server. Option B: use Node under a dedicated non-root service account and your existing process supervisor. Default bind is loopback. Use a separate port if 3000 is occupied; do not change the ERP service. Docker build and actual hosting were not tested here.

Use your existing TLS reverse proxy, a separate staging hostname and authentication or VPN access. Proxy to 127.0.0.1:3000. Do not expose the Node port publicly. Do not replace existing ERP proxy configuration. Noindex is not access control. Keep the staging site restricted and use synthetic data only. Check `/healthz` and `/api/v1/integration/status`. The latter must remain disconnected until real integration is verified.

## Release blockers
- Official logo, photos, contact information and approved legal copy.
- Full five-language content, accessibility and visual browser verification.
- Complete pending requirements in requirements-register.csv, including CMS and authenticated portals.
- Real ERP API contract, authentication, tenant scope, secure uploads, OTP, application lifecycle, notifications, PDF/QR and end-to-end verification.
- All 80 product tests, security review, AQW-P00 final acceptance and owner go-live approval.

Do not switch production DNS or enable recruitment before these gates pass. No ERP code or credentials are included. Keep a backup of the previous deployment and reverse proxy configuration; rollback by restoring the previous verified website release, without modifying ERP data.
