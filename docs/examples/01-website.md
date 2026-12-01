# Walkthrough: from idea to a live website

*Illustrative walkthrough of how the skills chain together. Your model's exact words will differ.*

**You:** "I bake cakes at home and want a website where people can see my cakes and order for a date."

| Step | Skill that kicks in | What you get |
|---|---|---|
| 1 | `building-anything` | "This is a small web app: a gallery plus an order form with a date. Stages: shape -> architect -> design -> data -> build -> verify -> ship." |
| 2 | `shaping-ideas-into-projects` | MVP: gallery of 12 cakes, order form (cake, date, contact), email to you for each order. Not now: online payments, accounts. First task today: pick the 12 best photos. |
| 3 | `editing-media` | A command that resizes the photos to WebP for the web and **strips GPS location** from them, written to `out/`, originals untouched. |
| 4 | `architecting-software` | One small app, a SQLite database, free-tier hosting, with a one-paragraph decision record. |
| 5 | `designing-interfaces` | Phone-first layout: big photos, a sticky "Order" button at the bottom, accessible form labels, colours from your logo. |
| 6 | `designing-databases` | Tables `cakes` and `orders` with a date check and only the contact fields you need, plus a 6-month deletion rule for old orders. |
| 7 | `building-web-apps` + `test-first-changes` | The order form working end to end, with server-side validation, spam protection and tests. |
| 8 | `reviewing-changes` + `verifying-before-done` | A review that checks the admin page is really behind a login, and proof that the tests pass. |
| 9 | `shipping-to-production` | Your domain with HTTPS, automatic backups, an uptime check and a one-click rollback. |

Throughout: `guarding-privacy-and-secrets` keeps customers' phone numbers out of logs and your email password out of the code.
