# Handoff: side hustles (Wallbird + bookstore)

_As of 2026-12-02. Branch: `claude/blissful-goodall-1v2fgs` (continues `claude/side-hustle-branding-dcrh7g`). Next session: start from this branch._

## State
- 🔒 Names locked: posters **Wallbird**; books **Huxley & Stone** or **Winslow & Hale** (owner picks after step 1).
- 🔒 Wallbird brand spec locked: `notes/side-hustles.md` §1 "Final Wallbird spec".
- Nothing bought, emailed or built yet. The live site is still Kern & Form.

## Done
- **Step 0: Wallbird branding (2026-12-02).**
  - Mark study: https://claude.ai/artifact/KuP7MwzFpJZ18aVxbyjfFS (`notes/brand/mark-study.html`). Superseded by the owner's picks.
  - Rating board, 105 options: https://claude.ai/artifact/RJSGk9LoksxnYPNrb2J9T1 (`notes/brand/rating-board.html`). Marks exported to `notes/brand/picks.json` (24 love). Live marks: ArtifactData `list` collection `marks`.
  - Owner answered the three open questions: Wall·bird with coral dot; gull off the d only for hero/social; big section = garden-filled gull.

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

1. **Bookstore domains** ← NEXT. Check huxleyandstone and winslowandhale on .co.uk, .de and .com (DNS + RDAP/WHOIS where reachable). Report a table; the owner picks a name.
2. **Trademarks.** Search "Wallbird" and the chosen bookstore name in the UK IPO, EUIPO and TMview, classes 16 and 35. Report any conflicts.
3. **Buy domains** (the owner does this). Wallbird: .co.uk, .de, .lt, .uk. Bookstore: per step 1.
4. **Supplier emails.** Draft them for the owner to send:
   - The Poster Club: dropship or reseller terms, UK shipping and customs, margins.
   - Gardners: trade account, EU/export dropship, VAT.
5. **Company.** Checklist for renaming and reactivating the MB (Registrų centras, VMI VAT, OSS registration).
6. **Compliance.** Summary of UK VAT for an overseas seller, plus German Impressum and LUCID. Recommend confirming with an accountant.
7. **Wallbird site** (this repo):
   - Rename Kern & Form → Wallbird across index.html, de/, lt/ and privacy.html.
   - Keep the design. Apply the locked spec. Replace favicon.png, icon-512.png, touch-icon.png, og-image.jpg.
   - Turn it from a studio site into a shop (Shopify or a similar store front end; decide with the owner).
8. **Bookstore site.** A new repo. Heritage London law-firm design.
9. **Launch** after 6 Feb 2027: UK → LT → DE.

## Watch out
- With `.nojekyll`, everything on `main` is public. Keep `notes/` off `main`, or delete it before merging.
- Domain checks so far used public DNS only. Always confirm at a registrar.
- Next-session prompt: `notes/NEXT-PROMPT.md`.
