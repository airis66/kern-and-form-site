# Project memory

This repo is the Kern & Form site (GitHub Pages, `.nojekyll`). It is being rebranded to **Wallbird**, a poster-dropshipping shop that keeps the current design (done on branch `claude/friendly-cerf-j3kpn4`; `main` is still Kern & Form).

- Plan, decisions and locked names: `notes/side-hustles.md`. Read it before any branding work.
- Next steps: `notes/HANDOFF.md`.
- Locked names:
  - Posters: **Wallbird** (no .com; .co.uk/.de/.lt/.uk)
  - Books: **Huxley & Stone** or **Winslow & Hale**
  - Don't propose new names unless asked.
- 🔒 Wallbird brand spec is locked (2026-12-02): `notes/side-hustles.md` §1 "Final Wallbird spec". In short: wordmark **Wall·bird** (upright Bodoni, coral middle dot), no bird in the main logo, gull flying off the d only for hero/social, the & kept only in copy, no logo animation, garden-filled gull section, coral gull favicon. Don't reopen it unless asked.

- 🔒 Go-live rule (owner, 2026-12-02): don't merge or push the Wallbird site to `main` until the Wallbird domains are bought. Then: switch `CNAME` to wallbird.co.uk, set up hello@wallbird.co.uk, delete `notes/`, merge (HANDOFF step 7d).

Warning: with `.nojekyll`, every file on `main` is publicly served, `notes/` included. Keep the planning notes off `main`, or delete them before merging.
