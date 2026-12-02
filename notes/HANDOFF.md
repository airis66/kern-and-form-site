# Handoff: side hustles (Wallbird + bookstore)

_As of 2026-12-02. Branch: `claude/friendly-cerf-j3kpn4` (continues `claude/blissful-goodall-1v2fgs`). Next session: start from this branch._

## State
- 🔒 Names locked: posters **Wallbird**; books **Huxley & Stone** or **Winslow & Hale** (owner picks after step 1).
- 🔒 Wallbird brand spec locked: `notes/side-hustles.md` §1 "Final Wallbird spec".
- Nothing bought or emailed yet. The live site (`main`, kernandform.com) shows the Wallbird rebrand since 2026-12-02 (commit effade4).
- Owner's order (2026-12-02): **Wallbird site first.** Domains (step 1, 3) wait; the owner buys them later.
- Owner decision (2026-12-02, changed same day): **Wallbird is live on `main` as a preview on kernandform.com** so the owner can see and edit it. Only site files were copied to `main` (no `notes/`, no `CLAUDE.md`). Ship later site changes the same way: `git checkout <branch> -- <site files>` on `main`, never a full merge.

## Done
- **Step 0: Wallbird branding (2026-12-02).**
  - Mark study: https://claude.ai/artifact/KuP7MwzFpJZ18aVxbyjfFS (`notes/brand/mark-study.html`). Superseded by the owner's picks.
  - Rating board, 105 options: https://claude.ai/artifact/RJSGk9LoksxnYPNrb2J9T1 (`notes/brand/rating-board.html`). Marks exported to `notes/brand/picks.json` (24 love). Live marks: ArtifactData `list` collection `marks`.
  - Owner answered the three open questions: Wall·bird with coral dot; gull off the d only for hero/social; big section = garden-filled gull.
- **Step 7a: Wallbird rebrand of this site (2026-12-02).** Design kept; locked spec applied.
  - index.html: Wall·bird hero (coral dot, thin white gull off the d), labels "Prints & posters" / "Opening 2027"; statement "A little colour for the nest." with gull bullets; garden-filled gull section "One bird, in bloom."; "The shop" cards No. 001–003 (Prints, Posters, Sets); contact band hello@wallbird.co.uk; footer Wall·bird + "Made with care & birdsong", coral italic email link.
  - Meta/OG/canonical → wallbird.co.uk (hreflang .lt, .de). de/ and lt/ redirect to wallbird.de / wallbird.lt.
  - privacy.html rewritten for the shop (pre-launch: email only).
  - New favicon.png, touch-icon.png, icon-512.png (coral gull on ink) and og-image.jpg (hero, 1200×630).
  - Dropped the Instagram/Facebook links (no Wallbird handles yet). `CNAME` still says kernandform.com on purpose.

## Locked Wallbird spec (summary)
- Wordmark **Wall·bird**: upright Bodoni Moda, coral middle dot. No italic "bird".
- Main logo has no bird. Hero/social variant: small italic gull flying off the d.
- The & is not in the name. Kept in copy: "Prints & posters" (hero label), a footer line.
- No logo animation. Garden keeps flowing.
- Hero: centred logo on the garden. Big masked section: garden-filled gull, "One bird, in bloom."
- Colours: ink #0E2A1D + coral #E2492B; ink-on-coral version for packaging or a promo band.
- Favicon/app icon: coral gull on ink. Social avatar: italic W or plain garden square.
- Taglines: "Prints & posters", "A little colour for the nest". Never "from Copenhagen".
- Details: mono labels, edition numbers "No. 014", gull bullets, coral italic links, film grain.
- Full detail and the gull SVG path: `notes/side-hustles.md` §1.

## Step-by-step next steps
Do one step at a time. After each: short report, update these notes, commit, push, wait for the owner's go-ahead. Ask before anything that costs money or sends email.

1. **Bookstore domains** (deferred by the owner; do later). Check huxleyandstone and winslowandhale on .co.uk, .de and .com (DNS + RDAP/WHOIS where reachable). Report a table; the owner picks a name.
2. **Trademarks.** Search "Wallbird" and the chosen bookstore name in the UK IPO, EUIPO and TMview, classes 16 and 35. Report any conflicts.
3. **Buy domains** (the owner does this). Wallbird: .co.uk, .de, .lt, .uk. Bookstore: per step 1.
4. **Supplier emails.** Draft them for the owner to send:
   - The Poster Club: dropship or reseller terms, UK shipping and customs, margins, **which countries they ship to** (Wallbird delivers wherever TPC does; site bullet says "Delivered to your door" until confirmed).
   - Gardners: trade account, EU/export dropship, VAT.
5. **Company.** Checklist for renaming and reactivating the MB (Registrų centras, VMI VAT, OSS registration).
6. **Compliance.** Summary of UK VAT for an overseas seller, plus German Impressum and LUCID. Recommend confirming with an accountant.
7. **Wallbird site** (this repo):
   - ~~7a. Rename to Wallbird, apply the locked spec, new icons and OG image.~~ Done 2026-12-02.
   - 7b ← NEXT. Owner reviews the rebrand (copy is placeholder: card texts, "Opening 2027", the two bullets).
   - 7c. Turn it from a studio site into a shop (Shopify or a similar store front end; decide with the owner). Then update privacy.html for orders and payments.
   - 7d. After domains are bought: switch `CNAME` to wallbird.co.uk, set up hello@wallbird.co.uk, reserve Instagram/Facebook handles and add the Follow links back. Until then, /de/ and /lt/ forward to wallbird.de/.lt, which don't resolve yet, and the contact email doesn't work.
8. **Bookstore site frame (future, reserve).** First stages only, as a frame to build on later. Don't start until the owner says so.
   - New repo (owner creates or approves it). Name stays open between Huxley & Stone / Winslow & Hale, so keep the name in one variable/place until picked.
   - Heritage London law-firm design: serif type, "&" between two surnames, restrained palette.
   - Stage 1: one-page holding site (name, line, "Opening 2027", contact) + privacy page + icons. Stage 2: catalogue layout for classics (Gardners dropship).
9. **Launch** after 6 Feb 2027: UK → LT → DE.

## Watch out
- With `.nojekyll`, everything on `main` is public. Keep `notes/` off `main`, or delete it before merging.
- Domain checks so far used public DNS only. Always confirm at a registrar.
- Next-session prompt: `notes/NEXT-PROMPT.md`.
