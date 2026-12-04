# Project memory

_Last updated 2026-12-04._

## Where the notes live (read first)
- Notes are kept on `claude/*` branches, never on `main`: `main` is the public site.
- Each session works on its own branch. Start from the **newest `claude/*` branch that has `notes/HANDOFF.md`**, and carry the notes forward on your branch:
  1. Fetch the branches: `git fetch origin 'refs/heads/claude/*:refs/remotes/origin/claude/*'`
  2. For each one, compare `git log -1 --format=%ci <branch> -- notes`.
- Base branch as of 2026-12-04: `claude/naming-round-12-1mn5t8` (naming rounds 12–14; before that `claude/epic-hopper-ljbsym`, rounds 10–11, and `claude/trusting-mendel-32txnc`, rounds 1–9).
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
- **Final five (2026-12-03), after 9 rounds:** **Emerai, Emeral, Ametist, Obsid, Amberdesk.** All gemstones. All free on .ai and .lt; .com taken (not needed).
  - Emerai: emerald + ai, the owner's own idea. Cleanest screen.
  - Emeral: emerald, cut short.
  - Ametist: amethyst; ametist.ai reads *ametistai* in Lithuanian.
  - Obsid: close to the Obsidian app, so check trademarks.
  - Amberdesk: Amber- is crowded in the Baltics.
- **Final pick: not made yet.** The owner reopened naming on 2026-12-04. **Round 15 is on the board, waiting for ratings** (see below). `notes/FINAL-PICK-PROMPT.md` is parked until there is a winner.
- Target domains (since 2026-12-04): **.com, .ai and .lt, all three free.** Don't buy without the owner.
- Taste learned (for any future naming): **short misspelled single words, 4–6 letters (5 ideal)**, one small change from a word you know at a glance (Emeral, Obsid, Kristl, Klocq). A readable word must stay underneath (round 13: pure -yl/-yn sounds were all no). Vary the twist style across a board. Not long, not complex (no stacked changes, y-overload, kw/ph tricks). Themes can vary; gems are the strongest thread. No "&", no "-form", no compounds. Full analysis: `notes/naming.md`, "Taste analysis (after 11 rounds)".
- Locked picks so far: Klocq, Alcayd, Ambrete, Ameryl, Agatyn, Ambryl, Crisyl (all three domains free); Emberyl, Emerai, Emeral, Ametist, Obsid, Amberdesk (.com taken). See `notes/naming.md`, "Locked picks".
- Rating board (rounds 1–9): https://claude.ai/artifact/396H7NbNs2XaKqLrrPZJxR
- **Round 10 (2026-12-04):** "not too good". **Round 11 (2026-12-04):** new brief, short misspelled words with **.com, .ai and .lt all free**. 210 names ranked in 3 tiers: https://claude.ai/artifact/K9wUNB1yebFcazkn6Ph193 . Rated: 3 maybe (Alcayd, Ambrete, Klocq); the rest no, "too long or too complex". Details in `notes/naming.md` ("Round 11 ratings").
- **Round 12 (2026-12-04):** short misspelled words, 4–6 letters. 125 names: 21 free on all three, 104 with .com taken (.ai and .lt free). Fewer than the 210 asked for, because the rest would be filler. Board: https://claude.ai/artifact/PhDof5T5PBhsTPVteV9xDh . Rated (all-free part only): 2 maybe (**Ameryl, Agatyn**), 19 no; "best so far, but still none". Details in `notes/naming.md` ("Round 12 ratings").
- **Round 13 (2026-12-04):** 120 short, clean names, **all free on .com, .ai and .lt** (Hostinger-confirmed), built on the Ameryl/Agatyn recipe: vowel start, a gem you know, soft -yl/-yn end. Board: https://claude.ai/artifact/FHbJ1CUTohH1SQt8YR9Zfm . Rated: 2 maybe (**Ambryl, Crisyl**), 118 no; "got worse… 90% ends with yl or yn… recalibrate".
- **Round 14 (2026-12-04):** built on the owner's 22 references (Lyft, Synq, Thinkr, Flowr, Simpli, Wondr, Plaid, Clover, Prism, Loom, Pivot…). All 22 have .com and .ai taken. Clean twists of everyday words are all taken on .com, so: 40 names free on all three (word + r, e.g. Birchr, Linenr, Acornr) and 80 in the reference styles with .ai + .lt free and .com taken (e.g. Byrch, Twyrl, Tulyp, Ydea, Gentli, Brooq). All Hostinger-confirmed. Board: https://claude.ai/artifact/3mEkY2uwWHtWFCCCMzUhqW . Rated: all 120 no ("Shorter / Simpler / Better sounding / With com free also"). Details in `notes/naming.md` ("Round 14").
- **Round 15 (2026-12-04):** 120 six-letter soft names (CVCVCV, e.g. Ledasa, Raleda, Nolire, Ranele), **all free on .com, .ai and .lt** (Hostinger-confirmed). 4–5 letters with .com free are gone (checked ~23,000). Use Verisign RDAP for .com, not DNS. Board: https://claude.ai/artifact/QNXw7J6VX6ieeSabwqhY7p . **Not rated yet.** Details in `notes/naming.md` ("Round 15").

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
