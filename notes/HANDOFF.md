# Handoff: side hustles (Wallbird + bookstore)

_As of 2026-12-02. Branch: `claude/side-hustle-branding-dcrh7g`._

## State
- Names are locked (see `notes/side-hustles.md`):
  - Posters: **Wallbird**
  - Books: **Huxley & Stone** or **Winslow & Hale** (owner decides)
- Nothing has been bought, emailed or built yet. The site is still Kern & Form.

## Done
- **Step 0 (2026-12-02): Wallbird mark study.** Proposal in `notes/side-hustles.md` §1 and https://claude.ai/artifact/KuP7MwzFpJZ18aVxbyjfFS. Recommended: Wall*bird* with a gull as the i-dot, & retired. Waiting for the owner to pick A/B/C.
- **Step 0b (2026-12-02): rating board.** 105 options in 11 groups (wordmark, ampersand, bird shape, placement, colour, animation, hero, masked section, icons, tagline, details) at https://claude.ai/artifact/RJSGk9LoksxnYPNrb2J9T1. The owner marks each Love / Maybe / No with notes. Read the marks with ArtifactData `list` on collection `marks` (doc id = option id, fields `v`, `note`) and `get` `notes/general`, then implement the loved options.
  - Picks read 2026-12-02 and summarised in `notes/side-hustles.md` §1. Open questions answered; final spec in `notes/side-hustles.md` §1 ("Final Wallbird spec"). Branding exploration done; next is step 1.

## Step-by-step next steps
Do one step at a time. Ask the owner before anything that costs money or sends email.

1. **Bookstore domains.** Check huxleyandstone and winslowandhale on .co.uk, .de and .com. Report the results; the owner picks a name.
2. **Trademarks.** Search "Wallbird" and the chosen bookstore name in the UK IPO, EUIPO and TMview, classes 16 and 35. Report any conflicts.
3. **Buy domains** (the owner does this). Wallbird: .co.uk, .de, .lt, .uk. Bookstore: per step 1.
4. **Supplier emails.** Draft them for the owner to send:
   - The Poster Club: dropship or reseller terms, UK shipping and customs, margins.
   - Gardners: trade account, EU/export dropship, VAT.
5. **Company.** Checklist for renaming and reactivating the MB (Registrų centras, VMI VAT, OSS registration).
6. **Compliance.** Summary of UK VAT for an overseas seller, plus German Impressum and LUCID. Recommend confirming with an accountant.
7. **Wallbird site** (this repo):
   - Rename Kern & Form → Wallbird across index.html, de/, lt/ and privacy.html.
   - Keep the design. Apply the "Final Wallbird spec" in `notes/side-hustles.md` §1.
   - Turn it from a studio site into a shop (Shopify or a similar store front end; decide with the owner).
8. **Bookstore site.** A new repo. Heritage London law-firm design.
9. **Launch** after 6 Feb 2027: UK → LT → DE.

## Watch out
- With `.nojekyll`, everything on `main` is public. Keep `notes/` off `main`, or delete it before merging.
- Domain checks so far used public DNS only. Always confirm at a registrar.
