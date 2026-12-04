# Handoff: AI automation side hustle

_As of 2026-12-04 (naming reopened). Base branch: `claude/naming-round-12-1mn5t8` (see CLAUDE.md for how to find the newest notes)._

## State
- **Main focus is Trading and Signeda.** They are outside this repo; leave them untouched.
- **Side hustle:** set up AI automation (Claude for Small Business + Claude Code) for local businesses. Plan: `notes/ai-automation.md`.
- **The site design stays;** the name and branding change. The live site (`main`, kernandform.com) still shows the Wallbird poster preview.
- **Naming: fourteen rounds done, no winner yet.** The brief: short words with one small twist, in the style of the owner's references (Lyft, Synq, Thinkr, Flowr, Simpli, Wondr, Plaid, Clover, Prism…), with .com, .ai and .lt free. Locked picks: Klocq, Alcayd, Ambrete, Ameryl, Agatyn, Ambryl, Crisyl, Emberyl, Emerai, Emeral, Ametist, Obsid, Amberdesk. Round 13: 2 maybe (Ambryl, Crisyl), "got worse". Round 14 (40 free on all three, 80 with .com taken) is on its board, waiting for ratings: https://claude.ai/artifact/3mEkY2uwWHtWFCCCMzUhqW . Open question: keep the .com rule? Details: `notes/naming.md`, "Round 14" and "Locked picks".
- **Teardown hasn't started:** `notes/teardown.md`.

## Steps
Do one at a time. After each: short report, update the notes, commit, push, and wait for the go-ahead. Ask before anything that costs money, sends email, deletes or cancels.

### 0. Name ← NOW: the owner rates round 14 and decides on the .com rule (board linked above; record ratings in `notes/naming.md`, "Round 14 ratings"); then the final pick (`notes/FINAL-PICK-PROMPT.md`, update its list first)
- Done: nine rating rounds (nearly 5,000 names checked) → final five: **Emerai, Emeral, Ametist, Obsid, Amberdesk**.
- To do:
  1. Re-check domains and prices (don't buy).
  2. Deeper checks: TMview/EUIPO, Lithuanian register, social handles, meanings.
  3. A side-by-side artifact of the five in the real site design, with a scorecard.
  4. The owner picks. Record it in `notes/naming.md` ("Final pick"), CLAUDE.md "Name", and here.

### 1. Teardown of old projects (Claude + owner, same day as step 0 or 2)
- Follow `notes/teardown.md`:
  - **Claude**, via Hostinger: remove the DNS records, turn off auto-renew, list the subscriptions.
  - **Owner**: delete the three repos (after the DNS step), check the email, ImprovMX.
- Keep kernandform.com live until step 5 is done.

### 2. Anthropic course and certificate (owner, ~2 h, free)
1. Make a free account at anthropic.skilljar.com.
2. Take "AI Fluency: Framework & Foundations" (recommended first).
3. Take "AI Fluency for Small Businesses". It ends with a quiz and a certificate with a verify link.
4. Save the verify link for the website and the pitch.

Wording: "completed Anthropic's AI Fluency for Small Businesses course". Never "Anthropic certified".

### 3. Own Claude account and self-setup (owner, Claude guides)
1. Buy **Claude Pro** (~$20/month) for yourself.
2. In the desktop app, open Cowork and switch on **Claude for Small Business**. This also confirms it works in Lithuania.
3. Connect Google Workspace.
4. Run the invoice chaser on a test invoice and note the friction. Claude turns it into `notes/install-checklist.md`.

### 4. Domain and email for the new name (owner buys)
- Buy the chosen .ai and/or .lt domain (Hostinger).
- Set up an email address on it (e.g. hello@...).

### 5. Website rebrand (Claude, this repo)
1. Keep the design; replace the name, logo wordmark, icons, OG image and all copy.
2. Pages and sections:
   - what we do (set up Claude for your business)
   - example workflows (invoice chaser, month-end, cash flow, leads, marketing)
   - how it works (call → one-afternoon install → monthly care)
   - price or "from"
   - about (the course certificate)
   - contact
3. Language: ask the owner (Lithuanian only, or LT + EN).
4. Rewrite `privacy.html` for a service business (contact form or email, client data).
5. Publish to `main` (site files only). Switch `CNAME` and the DNS to the new domain. Then finish the teardown of kernandform.com.

### 6. Company, tax, legal (owner + accountant; Claude prepares)
- Revive and rename the Lithuanian MB.
- Ask an accountant about VAT: B2B services, the reverse charge, and whether LT VAT registration is needed.
- Claude drafts: a simple service agreement and a data-processing agreement (have them checked).

### 7. Sales kit (Claude drafts, in LT + EN)
- one-page offer and price list
- pitch script and objection answers
- qualifying questions
- install checklist (from step 3)
- one-page client reference sheet
- follow-up email
- monthly report template

### 8. Pilots (owner)
- One or two businesses the owner knows (e.g. Ti amo, MZ Beauty), at a discount, in exchange for a testimonial and a case study.
- Each client buys their own Claude plan: **Pro** if solo; **Team** ($25/seat/month, minimum 2 seats) if 2+ people use it.

### 9. First paying clients and retainer
- Find them: walking in, LinkedIn, local Facebook groups, referrals at day 30.
- Retainer: one new workflow a month plus a quarterly review.
- Use Claude Code for custom automations the ready-made workflows don't cover.
- Later: consider applying to Anthropic's Claude Partner Network.

## Watch out
- With `.nojekyll`, everything on `main` is public. Keep `notes/` and `CLAUDE.md` off `main`.
- Domain checks by DNS alone can be wrong; always confirm at the registrar.
- Prompts: `notes/FINAL-PICK-PROMPT.md` (now: pick the name), then `notes/NEXT-PROMPT.md` (build session). `notes/NAMING-PROMPT.md` is done (the naming rounds).
