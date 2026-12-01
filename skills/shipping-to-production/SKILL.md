---
name: shipping-to-production
description: Takes a working project live safely and keeps it running - choosing hosting, configuring environments and secrets, CI/CD, domain and HTTPS, database migrations on deploy, health checks, monitoring and logs, backups, rollback plan and a launch checklist; also app-store and package releases. Use when the user wants to deploy, publish, launch, host, release, go live, set up CI/CD, a domain or SSL, or asks "how do I put this online", "publică aplicația", "pune site-ul online".
license: MIT
metadata:
  author: "Rozi"
  category: creation
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Shipping to production

Shipping isn't the moment code goes online; it's the moment you can safely change it again tomorrow. Every deploy needs a way back.

## Procedure

1. **Pick hosting** that matches the architecture and budget (static host, platform-as-a-service, container host, a VPS only if the user can maintain it). State the monthly cost estimate.
2. **Environments**: at least local and production; a staging copy for anything with users or payments.
3. **Secrets and config** in the host's secret store; the repo has `.env.example` with names only.
4. **CI/CD**: on every push run tests, linters and a secret scan; deploy automatically from the main branch only when CI is green.
5. **Domain and HTTPS**: DNS records, automatic certificates, redirect HTTP to HTTPS, set security headers (HSTS, CSP where practical).
6. **Database on deploy**: migrations run as a step; backups automatic; restore tested once before launch.
7. **Health and monitoring**: a `/health` endpoint; uptime check; error tracking; logs without personal data; alerts to a real person.
8. **Rollback plan**: one command or button to return to the previous version; practise it once.
9. **Launch checklist** (below), then ship, then watch logs and errors for the first hour.

## Launch checklist

- [ ] CI green, including secret scan
- [ ] Secrets only in the host's secret store; debug mode off
- [ ] HTTPS with redirect; security headers set
- [ ] Backups on; restore tested
- [ ] Health check and uptime alert configured
- [ ] Error pages friendly; logs free of personal data
- [ ] Privacy policy and cookie consent where needed
- [ ] Rollback tested
- [ ] Owner knows how to deploy, roll back and rotate secrets (written in the README)

## Releases beyond the web

- **Mobile stores**: follow each store's review guidelines; declare data collection honestly in the privacy labels; use staged rollouts.
- **Packages and CLIs**: semantic versioning, changelog, signed releases where the ecosystem supports it, publish from CI with a scoped token.
- **Desktop apps**: code signing per OS; auto-update over HTTPS only.

## Example

Static portfolio: build in CI -> deploy to a static host on merge to `main` -> custom domain with automatic HTTPS -> uptime check on the home page -> rollback = redeploy previous build. Cost: free tier.

## Privacy & security

- Production deploys and DNS changes are outward-facing and hard to reverse: confirm with the user before running them, and say exactly what will change.
- Use scoped, short-lived deploy tokens; never personal passwords in CI.
- Don't copy production data to staging unless anonymized.
- Turn off directory listing, debug pages and default admin accounts.

## Self-check

- [ ] Hosting and cost stated; user confirmed the deploy
- [ ] Secrets in secret store; CI with secret scan
- [ ] HTTPS, backups, monitoring, rollback in place
- [ ] Launch checklist completed
