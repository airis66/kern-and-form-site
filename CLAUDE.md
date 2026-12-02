# Project memory

This repo is the Kern & Form site (GitHub Pages, `.nojekyll`). It is being rebranded to **Wallbird**, a poster-dropshipping shop that keeps the current design (work branch `claude/friendly-cerf-j3kpn4`; live on `main` since 2026-12-02).

- Plan, decisions and locked names: `notes/side-hustles.md`. Read it before any branding work.
- Next steps: `notes/HANDOFF.md`.
- Locked names:
  - Posters: **Wallbird** (no .com; .co.uk/.de/.lt/.uk)
  - Books: **Huxley & Stone** or **Winslow & Hale**
  - Don't propose new names unless asked.
- 🔒 Wallbird brand spec is locked (2026-12-02): `notes/side-hustles.md` §1 "Final Wallbird spec". In short: wordmark **Wall·bird** (upright Bodoni, coral middle dot), no bird in the main logo, gull flying off the d only for hero/social, the & kept only in copy, no logo animation, garden-filled gull section, coral gull favicon. Don't reopen it unless asked.

- Wallbird is live on `main` (kernandform.com preview) since 2026-12-02. Publish site changes by copying only site files to `main` (`git checkout <branch> -- index.html privacy.html ...`); never merge `notes/` or `CLAUDE.md` into `main`. After the Wallbird domains are bought: switch `CNAME` to wallbird.co.uk and set up hello@wallbird.co.uk (HANDOFF step 7d).

Warning: with `.nojekyll`, every file on `main` is publicly served, `notes/` included. Keep the planning notes off `main`, or delete them before merging.
