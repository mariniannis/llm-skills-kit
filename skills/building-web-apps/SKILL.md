---
name: building-web-apps
description: Builds websites and web applications end to end - pages, forms, accounts, dashboards, shops, APIs - in small working increments that are responsive, accessible, fast and secure by default (input validation, authentication, authorization, CSRF and XSS protection). Use when the user wants a site, landing page, portfolio, blog, web app, admin panel, online shop, booking system, REST or GraphQL API, or to add a feature to an existing web project. Romanian, for example "fă-mi un site", "aplicație web", "magazin online".
license: MIT
metadata:
  author: "Rozi"
  category: creation
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Building web apps

Ship a thin slice that works end to end, then thicken it. A page that saves to a real database beats ten mocked screens.

## Procedure

1. **Confirm the slice**: one user, one goal, one path ("a visitor books a slot and gets a confirmation"). Shape and stack come from `shaping-ideas-into-projects` and `architecting-software` if not settled.
2. **Run the skeleton** locally and confirm the user can run it too (exact commands in the README).
3. **Build the slice vertically**: route -> page/UI -> server logic -> database -> back to the UI. Commit when it works.
4. **Add the defaults below** as you go, not at the end.
5. **Test**: one automated test per server rule (`test-first-changes`); one end-to-end check of the slice in a real browser if you can run one (for example Playwright); manual check on a phone-width viewport.
6. **Next slice.** Repeat. Keep a list of what exists in the README.

## Defaults every web project gets

| Area | Default |
|---|---|
| Responsive | mobile-first CSS, fluid layout, no horizontal scroll at 360 px wide |
| Accessible | semantic HTML (`button`, `nav`, `label`), alt text, visible focus, colour contrast 4.5:1, works with keyboard only |
| Fast | compressed images in modern formats with width/height set, lazy-load below the fold, no blocking scripts |
| SEO and sharing | `title`, meta description, Open Graph tags, `sitemap.xml` for content sites |
| Errors | friendly error pages; server logs without personal data |
| Config | environment variables; `.env.example` lists names only |

## Security defaults (non-negotiable)

- Validate and type-check every input on the server; never trust the client.
- Parameterized queries or an ORM; never build SQL from strings.
- Escape output by default (template auto-escaping); avoid raw HTML injection APIs.
- Authentication through the framework or a provider; if you must store passwords, hash them with Argon2id (or scrypt/bcrypt when Argon2id is unavailable), following the current OWASP Password Storage Cheat Sheet.
- Check **authorization** on every request that reads or changes data ("is this user allowed to see *this* record?").
- CSRF protection on forms, secure cookies (`HttpOnly`, `Secure`, `SameSite`), HTTPS only.
- Rate-limit login, signup and contact forms; add spam protection.
- Payments only through a payment provider's hosted checkout; never store card numbers.

## Example slice

"Visitors can join the newsletter."
- UI: form with an email field and label -> POST `/subscribe`.
- Server: validate email format, rate-limit by IP, store email + consent timestamp, send double opt-in link.
- DB: `subscribers(id, email UNIQUE, confirmed_at, consent_at)`.
- Tests: invalid email rejected; duplicate handled; unconfirmed emails not mailed.
- Privacy: privacy notice link next to the form, unsubscribe link in every email.

## Privacy & security

- Collect only fields the feature needs; record consent where the law requires it (newsletter, analytics cookies).
- Prefer privacy-friendly analytics, or none; no third-party trackers without a consent banner in the EU.
- Never paste real user data into prompts while debugging; use seed data.
- Keep admin pages behind authentication and authorization, never just "hidden URLs".

## Self-check

- [ ] Slice works end to end and the user can run it
- [ ] Responsive, keyboard-accessible, images optimized
- [ ] Inputs validated server-side; authorization checked per record
- [ ] No secrets in code; `.env.example` only lists names
- [ ] Tests for the server rules pass
