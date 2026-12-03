# Project memory

_Last updated 2026-12-03. Memory branch: `claude/affectionate-cannon-mrk9t0`. It replaces the notes on `claude/friendly-cerf-j3kpn4`, `claude/blissful-goodall-1v2fgs` and `claude/side-hustle-branding-dcrh7g`, which are out of date (they still plan the poster shop)._

## Owner's priorities (2026-12-03)
1. **Main focus: Trading and Signeda.** Not part of this repo. Leave them untouched unless the owner asks.
2. **Side hustle: setting up AI automation for local businesses.** It uses Claude for Small Business in Cowork, plus Claude Code for custom work. This repo's site will become the website for it.
   - **The name is still open.** Don't rename the site or suggest names until the owner asks.
   - Plan and what we learned: `notes/ai-automation.md`.
   - Next steps: `notes/HANDOFF.md`.
3. **Stopped or on hold** (details in `notes/side-hustles.md`):
   - **Posters (Wallbird): stopped 2026-12-03.** Both shop models needed UK and DE VAT registration ("No for now"). The Wallbird plans and brand files were dropped from these notes and survive only in git history.
   - **Bookstore: on hold ("maybe later").** Saved names: **Huxley & Stone** and **Winslow & Hale**.

## Repos
- Keep only this repo (`airis66/kern-and-form-site`, kernandform.com).
- The owner deletes the others in GitHub, because the session proxy can't delete repos:
  - `kern-and-form-site-uk` (kernandform.co.uk)
  - `kern-and-form-site-de` (kernandform.de)
  - Probably `kern-and-form-site-lt` too (owner to confirm).
- After deleting them, remove the DNS records that point kernandform.co.uk and kernandform.de at GitHub Pages. Otherwise someone else could serve a site on those domains.

## Site rules
- `main` is live on GitHub Pages (`.nojekyll`), so every file on `main` is public. Keep `notes/` and `CLAUDE.md` off `main`.
- To publish site changes, copy only the site files to `main` (`git checkout <branch> -- index.html privacy.html ...`). Never do a full merge.
- `main` still shows the Wallbird poster preview from 2026-12-02. It changes when the AI automation site is built (HANDOFF step 6).
- The repo is public, so these branch notes can be read on GitHub too.
