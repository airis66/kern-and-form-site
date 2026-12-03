# Project memory

_Last updated 2026-12-03._

## Where the notes live (read first)
- Notes are kept on `claude/*` branches, never on `main`: `main` is the public site.
- Each session works on its own branch. Start from the **newest `claude/*` branch that has `notes/HANDOFF.md`**, and carry the notes forward on your branch:
  1. Fetch the branches: `git fetch origin 'refs/heads/claude/*:refs/remotes/origin/claude/*'`
  2. For each one, compare `git log -1 --format=%ci <branch> -- notes`.
- Base branch as of 2026-12-03: `claude/trusting-mendel-32txnc` (naming round 1; before that `claude/affectionate-cannon-mrk9t0`).
- Older notes on `claude/friendly-cerf-j3kpn4`, `claude/blissful-goodall-1v2fgs` and `claude/side-hustle-branding-dcrh7g` are out of date (they still plan the poster shop).

## Owner's priorities (2026-12-03)
1. **Main focus: Trading and Signeda.** Not part of this repo. Leave them untouched unless the owner asks.
2. **Side hustle: AI automation setup for local businesses** (Claude for Small Business in Cowork, plus Claude Code for custom work). This repo's site becomes its website.
   - Plan and facts: `notes/ai-automation.md`.
   - Step-by-step: `notes/HANDOFF.md`.
   - Teardown of the old projects: `notes/teardown.md`.
3. **Stopped or on hold** (details in `notes/side-hustles.md`):
   - Posters (Wallbird): **stopped** 2026-12-03, because it needed UK and DE VAT.
   - Bookstore: **on hold.** Saved names: **Huxley & Stone**, **Winslow & Hale**.

## Name
- **Being chosen now** in a separate naming session (prompt: `notes/NAMING-PROMPT.md`). Results go to `notes/naming.md`.
- Target domains: **.ai** and **.lt**.
- Don't invent names outside that work unless the owner asks.

## Design: stays (the owner loves it)
- What stays:
  - painted-garden WebGL hero
  - Bodoni Moda (display), Inter Tight (text), Geist Mono (labels)
  - ink `#0E2A1D` + coral `#E2492B`
  - mono labels, edition-style numbering, film grain
  - the small italic gull mark: it can stay if the new name fits a bird
- What changes: only the **name, branding and copy**. All Wallbird wording goes ("Prints & posters", "A little colour for the nest", "One bird, in bloom.", hello@wallbird.co.uk).

## Repos and domains
- Keep only this repo (`airis66/kern-and-form-site`).
- **The owner deletes** `kern-and-form-site-uk`, `-de` and `-lt` in GitHub; the session proxy can't delete repos.
- All four kernandform domains (.com, .co.uk, .de, .lt) are at **Hostinger** and point at GitHub Pages. The teardown order is in `notes/teardown.md`.
- **Keep kernandform.com serving the site** until the new domain works.

## Site rules
- `main` is live on GitHub Pages (`.nojekyll`): every file on `main` is public. Keep `notes/` and `CLAUDE.md` off `main`.
- To publish, copy only the site files to `main` (`git checkout <branch> -- index.html privacy.html ...`). Never do a full merge.
- The repo is public, so branch notes can be read on GitHub too.

## Working rules
- One step at a time. After each step: short report, update the notes, commit, push, wait for the go-ahead.
- Ask before anything that costs money, sends email, deletes or cancels.
