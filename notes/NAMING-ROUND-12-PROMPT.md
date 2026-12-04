# Prompt: naming round 12 (short, misspelled)

_Written 2026-12-04 after round 11. Connect Hostinger first at claude.ai/customize/connectors if it isn't connected (connectors load when a session starts). Then paste everything between the lines into a new Claude Code session on `airis66/kern-and-form-site`._

---

Name my AI automation side business: naming round 12. Names only. Don't touch the live site and don't buy anything.

**Setup**
1. Run `git fetch origin 'refs/heads/claude/*:refs/remotes/origin/claude/*'`.
2. Start from the newest `claude/*` branch that has `notes/HANDOFF.md` (`claude/epic-hopper-ljbsym` or newer). Carry the notes forward on your own branch.
3. Read CLAUDE.md. Then read these sections of `notes/naming.md`: "Taste analysis (after 11 rounds)", "Locked picks" and "Round 11".
4. `notes/naming-data/` holds:
   - `shown.txt`: every name I've already seen. Never show these again.
   - `taken.txt`: names already checked and taken. Skip them.
   - `free-unshown.txt`: names free on .com, .ai and .lt that I haven't seen, sorted by length. Most are weak, but mine the short ones.
   - `check3.py`: the DNS checker. It checks .com first, then .ai, then .lt (via DOMREG).

**The business**
- I set up AI automation for local businesses with Claude for Small Business and Claude Code: chasing unpaid invoices, month-end, cash flow, leads and marketing.
- It runs through my Lithuanian company. Clients are in Lithuania first, maybe the UK later, so the name must work for Lithuanian and English speakers.
- The site design stays: painted-garden hero, Bodoni Moda, ink green and coral.

**What I want: SHORT, MISSPELLED words**
- **4 to 6 letters, 5 is ideal. One or two syllables.** Round 11 had many names I liked but marked no because they were too long or too complex.
- **One small change from a real word I recognise at a glance:**
  - drop the end: Emerald → Emeral, Obsidian → Obsid
  - drop a vowel: Crystal → Kristl
  - swap one letter: Clock → Klocq, Alkaid → Alcayd
- **Keep it simple:**
  - at most one unusual letter (k, y, q, x or z)
  - never stack two or three changes (Ekwynox, Trankwyl, Kytryn are too complex)
  - no y-overload, no kw, no ph swaps, no doubled letters, no consonant pile-up at the end (Krymsn)
- **Good sounding, easy to remember, easy to read and type, one obvious way to say it.** It should sound like a premium tech or AI brand. My references: Cursor, Claude, Gemini, DeepSeek, DeepMind, Nvidia, Oracle, Velvet.
- **Themes can vary:** gems (my strongest thread), stars, objects, nature, music, science, anything. A hidden meaning or story is a bonus; the sound comes first.
- **Domains: .com, .ai and .lt must all be free.**

**The bar**
- **Liked:** Klocq, Alcayd, Ambrete, Emberyl, Emerai, Emeral, Kristl, Cristl, Obsid, Opsid, Olivin, Ametist, Silfur, Osvald, Sidon, Herona, Opalas. Match this level or beat it.
- **No to:**
  - long or complex names
  - compounds and two-word names, "&", "-form"
  - added endings (Crystin, Opalyn)
  - Latin or Greek jargon (Kogyto, Radyks)
  - obscure minerals, birds, fabrics
  - everyday food, herb or office words with a k or y swapped in (Byscoti, Reseipt)
  - soft real-word trims (Sendal, Belveder, Pavil, Vermil, Cadby)
  - "th", Lithuanian letters, real Lithuanian words, Nordic words
  - anything close to a big brand (Mistral, Obsidian, Oracle, Gemini, Lyft)

**Known problem:** about 17,500 names have been checked so far. Every clean 4–6-letter misspelling of an everyday word is already registered on .com. So:
- Search recognisable but less common roots, cut to 4–6 letters.
- Check .com first.
- Confirm every name you show at Hostinger with `domains_availability_check` (tlds ai, lt, com; up to 20 per multi-execute). DNS "free" is sometimes wrong.
- If too few names pass all three domains, don't pad with long or weak names. Add a separate, clearly marked section, "Short and great, but .com taken" (with .ai and .lt free), so I can judge that trade-off myself.

**Deliverable**
1. A rating board artifact like round 11 (https://claude.ai/artifact/K9wUNB1yebFcazkn6Ph193; read it and reuse its layout and code):
   - ranked tiers, best first, with honest labels: call a name strong only if it clears the bar
   - each card shows the name, the word underneath and its story in one line, the status of .com, .ai and .lt, any risk flags, and a TMview link
   - Love / Maybe / No buttons, "Make this the one", a note field and "Copy my picks"
   - ratings saved in the artifact database, readable and writable only by me (owner-only)
2. Aim for 150 names. Fewer is fine if the rest would be filler; tell me how many passed.
3. Before you show the board, web-search the top tier for companies or brands with the same or a near name. Also check for bad meanings in English, Lithuanian, Russian and Polish.
4. Afterwards:
   - Save round 12 in `notes/naming.md`: the names, the checks, and my ratings when I give them.
   - Add the new names to `notes/naming-data/shown.txt`.
   - Commit and push to your branch. Never put notes/ or CLAUDE.md on main.

**Rules**
- Keep replies short (TLDR).
- One step at a time.
- Ask before anything that costs money, sends email, deletes or cancels.

---
