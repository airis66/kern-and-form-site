# Teardown: old projects (Kern & Form, Wallbird)

_Inventory checked 2026-12-03 with public DNS (dns.google). Nothing changed yet._

## Goal
Stop everything tied to Kern & Form and Wallbird, with nothing left renewing and no loose ends. Keep this repo and its design; it becomes the AI automation site.

## Inventory
| Thing | Where | What it does now | Action | Who |
|---|---|---|---|---|
| kernandform.com | Hostinger (NS dns-parking.com) | A → GitHub Pages (this repo, live site); MX → Hostinger email | Turn off auto-renew **now**. Keep DNS until the new domain serves the site, then remove the A records. | Claude (Hostinger tools) or owner (hPanel) |
| kernandform.co.uk | Hostinger | A → GitHub Pages (repo `-uk`); MX → Hostinger email | Remove the GitHub Pages A records, turn off auto-renew | Claude / owner |
| kernandform.de | Hostinger | A → GitHub Pages (repo `-de`); MX → ImprovMX (forwarding) | Remove the A records and the ImprovMX MX, turn off auto-renew; remove the domain from ImprovMX | Claude (DNS) + owner (ImprovMX) |
| kernandform.lt | Hostinger | A → GitHub Pages (repo `-lt`); no MX | Remove the A records, turn off auto-renew | Claude / owner |
| Hostinger email (kernandform.com / .co.uk) | Hostinger | Mailboxes or forwarding | Owner checks for mail worth keeping, then turns off renewal | Owner, Claude lists it |
| Other Hostinger subscriptions | Hostinger | Unknown (hosting plan? website builder?) | List them all; turn off renewal for anything Kern & Form | Claude lists, owner confirms |
| Repo `kern-and-form-site-uk` | GitHub | Serves kernandform.co.uk | Delete | **Owner** (GitHub → repo → Settings → Danger Zone) |
| Repo `kern-and-form-site-de` | GitHub | Serves kernandform.de | Delete | **Owner** |
| Repo `kern-and-form-site-lt` | GitHub | Serves kernandform.lt | Delete | **Owner** |
| Old branches in this repo | GitHub | Poster notes (`friendly-cerf`, `blissful-goodall`, `side-hustle-branding`), old studio work (`ecstatic-lamport`), research (`zen-brahmagupta`), client branding (`blissful-babbage`, `intelligent-planck` = Ti amo; `mz-beauty-brand-board`) | Owner decides per branch. **Keep the client branding branches** (Ti amo, MZ Beauty). | Owner decides; Claude deletes if allowed, otherwise lists |
| wallbird.* | Not registered (NXDOMAIN) | Nothing | Nothing to cancel | — |

## Order (safe)
1. Remove the GitHub Pages DNS records for .co.uk, .de and .lt first. Then delete the three repos. If the repos go first, a stranger could claim those domains on GitHub Pages while the DNS still points there.
2. Turn off auto-renew on all four kernandform domains. They then expire on their own; no refunds to chase.
3. Email: owner checks the Hostinger mailboxes, saves what matters, then turns off renewal.
4. kernandform.com goes last: after the new domain is live and `CNAME` points to it.

## Rules
- Turning off auto-renew and removing DNS records can be undone. **Cancelling or deleting can't**, so always show the change and ask first.
- If the Hostinger tools aren't connected in the session, give the owner the exact hPanel clicks instead. To connect them: claude.ai/customize/connectors, then start a new session.
