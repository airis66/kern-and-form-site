# Side hustles: plan and decisions

_Last updated: 2026-12-02 (Wallbird spec locked; site rebranded on branch `claude/friendly-cerf-j3kpn4`)_

## 🔒 Locked names
| Shop | Name | Status |
|---|---|---|
| Poster shop | **Wallbird** | 🔒 LOCKED |
| Bookstore | **Huxley & Stone** or **Winslow & Hale** | 🔒 Final two; owner picks later |
| Wallbird brand spec | Wall·bird wordmark, gull, garden (see §1 "Final Wallbird spec") | 🔒 LOCKED 2026-12-02 |

Naming is closed. Don't generate new names unless the owner asks.
The Wallbird brand spec is locked too: implement it, don't reopen it unless the owner asks.

## 1. Wallbird (posters)
- Rebrand of Kern & Form (done on branch 2026-12-02, not yet on `main`): keep the current site design (painted-garden WebGL, Bodoni Moda / Inter Tight / Geist Mono, ink #0E2A1D + coral #E2492B). Replace the name and copy.
- Mark: first proposal (italic "bird", gull as i-dot, landing animation) was **superseded** by the owner's picks below. Study: https://claude.ai/artifact/KuP7MwzFpJZ18aVxbyjfFS (source `notes/brand/mark-study.html`).
- Supplier: **The Poster Club** (Denmark). Ask whether they have a dropship or reseller programme.
- **Domains: no .com.** wallbird.com is held by HugeDomains (about €4k): rejected.
  - Buy: **wallbird.co.uk** (main), **wallbird.de**, **wallbird.lt**, **wallbird.uk** (protection).
  - All were free as of 2026-12-02 (public DNS). Confirm at a registrar.
  - Spare fallbacks, also free: wallbird.eu, thewallbird.com.
- Launch order: **UK → LT → DE.**
- Compliance to check:
  - UK VAT registration for an overseas seller (orders ≤ £135).
  - UK customs on shipments from DK.
  - DE: Impressum page and LUCID packaging registration.

### Owner's picks from the rating board (2026-12-02)
Board: https://claude.ai/artifact/RJSGk9LoksxnYPNrb2J9T1 (105 options; ids below).
- **Wordmark:** loves all-roman *Wallbird* (W01) and *Wall·bird* with a middle dot (W09). **Rejected the italic "bird"** (W02), italic, caps, lowercase, two lines, coral word. Maybe: wide caps, mono.
- **Ampersand: keep it as heritage, not in the name.** Loves: in plain copy "Prints & posters" (A02), as a big garden-filled section ornament (A03), footer line (A04), & turned into a bird (A06). No: retire fully, "Wall & Bird".
- **Bird shape:** loves gull italic (B01), gull thinner (B02), round sitting bird (B07), flock of three (B11), and also "no bird" (B12). Maybe feather. No: symmetric, ball, swallow, pen stroke, ball bird, V.
- **Bird placement:** loves gull flying off the d (P04). Maybe: i-dot, over the ll, inside the b, under the name. No: lockups (symbol left/above), between words, replacing the i.
- **Colour:** loves ink on coral background (C07). Maybe: ink + coral bird, white on garden, white on ink, yellow bird. No: all ink, all coral, blue, pink, seasonal.
- **Animation: no logo animation.** Every motion option rejected; maybe only "little hop" and "garden only".
- **Hero:** centred name on the garden, as now (H01). Maybe: white page with poster grid, garden in a frame.
- **Big masked section:** undecided (all maybe except poster frame = no). With A03/A06 loved, the & likely stays here.
- **Icons:** loves coral gull on ink (I01), italic W (I04), plain garden square (I08).
- **Taglines:** loves "Prints & posters" (T05, **without "from Copenhagen"**) and "A little colour for the nest" (T07). No: "Posters worth a nail".
- **Details:** loves mono labels (D01), edition numbers "No. 014" (D02), gull as bullet (D07), coral italic links (D08), film grain (D10). No: stamp edges.
- Decided 2026-12-02 (owner answers):
  - Wordmark: **Wall·bird**, upright Bodoni, small coral middle dot.
  - Gull: main logo has no bird. A variant with a small italic gull flying off the d is for the hero and social posts.
  - Big masked section: **the gull** filled with the garden ("One bird, in bloom.").

#### 🔒 Final Wallbird spec (LOCKED 2026-12-02, for step 7)
Raw marks: `notes/brand/picks.json`. Board source: `notes/brand/rating-board.html`. Gull SVG (viewBox 0 0 200 100):
`M6 64 C42 18 80 20 99 72 C82 40 48 34 6 64Z M99 72 C116 28 150 14 196 32 C152 24 124 40 103 76Z` (thinner B02: `M6 64 C42 24 80 24 99 72 C84 44 50 36 6 64Z M99 72 C116 32 150 18 196 32 C152 28 124 42 101 74Z`).
- Logo: Wall·bird (coral dot). Hero/social variant adds the gull (B01/B02 italic, thin) leaving the d.
- The &: not in the name. Kept in copy ("Prints & posters" as the hero label) and as a footer line. Owner also loved a rotated &-bird (A06); use it as an ornament if a spot comes up.
- Colours: ink + coral as now; coral-background version (ink type) for packaging or a promo band.
- Motion: no logo animation. The garden keeps flowing. Maybe later: a small hop.
- Hero: centred logo on the garden, as now.
- Big section: garden-filled gull, "One bird, in bloom."
- Icons: favicon/app icon = coral gull on ink. Social avatar = italic W or plain garden square (owner loved both; pick per platform).
- Taglines: "Prints & posters" and "A little colour for the nest". No "from Copenhagen".
- Details: mono labels for sizes/prices, edition numbers (No. 014), gull as list bullet, coral italic links, film grain on photos. Maybe: hanging pin, thin white frames, pill buttons, garden strip dividers.
- Also liked (no spot yet): round sitting bird (B07), flock of three (B11).

## 2. Bookstore (classics)
- Site: a reserve frame (holding page, then catalogue) is a future task; see HANDOFF step 8.
- Penguin Classics and similar, dropshipped via **Gardners** (UK; ask about their EU/export service).
- Economics: thin margins, low demand, heavy competition. Built because it fits the owner.
- Brand: old-money London, a premium law firm's look. Two surnames joined by "&", serif type, heritage.
- Markets: .co.uk, .de (maybe .com). **Skip LT.**
- Domains: not checked yet for the two finalists. huxleyandstone.com is taken. Check winslowandhale.* and huxleyandstone.co.uk/.de.

## 3. Later: the 66 trading app
- App Store subscription for traders; rename it; add prop-firm/broker APIs for automatic stats (if possible).

## Company
- Revive the old Lithuanian **MB** and rename it. Both shops trade under it.

## Timing
- Dec 2026 to Jan 2027: prep (domains, suppliers, company, design).
- **Launch after 6 Feb 2027** (Lunar New Year, when the Goat year starts).

## Naming rules learned (from the owner's taste)
- Every name must pass 4 tests: **looks good, sounds good, easy to remember, easy to type.**
- Books:
  - Pattern: a crisp 2-syllable surname, "&", then a 1-syllable word with only one spelling (Stone, Hale, Vane, Crane).
  - Avoid Grey/Locke (Gray/Lock typos), awkward clusters (Fitzroy) and hard spellings (Albemarle).
- Posters:
  - Wants catchy and short, not obscure.
  - Rejected: botanical Latin, French words with accents, pigment/typography compounds ("weird"), "Amper-" compounds.
  - Short catchy words are almost always taken on .com.
