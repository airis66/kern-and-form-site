# Handoff: AI automation side hustle

_As of 2026-12-03. Branch: `claude/affectionate-cannon-mrk9t0`. Next session: start from this branch._

## State
- **Main focus is Trading and Signeda.** They are outside this repo; leave them untouched.
- **Side hustle:** set up AI automation (Claude for Small Business + Claude Code) for local businesses. The name is open.
- **Stopped:** posters (Wallbird), because they needed UK and DE VAT registration.
- **On hold:** bookstore (names saved in `notes/side-hustles.md`).
- **Live site:** `main` (kernandform.com) still shows the Wallbird poster preview.
- **Repos:** `kern-and-form-site-uk` and `-de` are still to be deleted by the owner; `-lt` is to be confirmed.

## Next steps
Do one step at a time. After each step: report, update the notes, commit, push, and wait for the owner's go-ahead. Ask before anything that costs money or sends email.

1. **Repos (owner).**
   - Delete `kern-and-form-site-uk` and `kern-and-form-site-de` (and `-lt` if wanted): GitHub → repo → Settings → General → Danger Zone → Delete this repository.
   - Then remove the DNS records for kernandform.co.uk and kernandform.de that point at GitHub Pages.
2. **Training (owner, ~2 h).** Take "AI Fluency: Framework & Foundations", then "AI Fluency for Small Businesses" on anthropic.skilljar.com and get the certificate.
3. **Self-setup (owner, Claude helps).**
   - Claude desktop app, Cowork, Claude for Small Business toggle. This also confirms it works outside the US.
   - Connect Google Workspace and run the invoice chaser on a test invoice.
   - Note the friction. Claude turns the notes into the install checklist.
4. **Market and price.**
   - Choose LT first or UK first, the target business types, and the setup fee and retainer.
   - Get the VAT answer from an accountant.
5. **Name.** The owner picks it. Use the naming rules in `notes/side-hustles.md`, and check the domains.
6. **Website (this repo).**
   - Turn the Wallbird preview into the services site. Keep the design; write new copy: what we do, the workflows, how it works, pricing or "from", contact.
   - Update `privacy.html`.
   - Publish to `main` the usual way (site files only).
7. **Sales kit, in Lithuanian and English:**
   - one-page offer
   - pitch script and objection answers
   - client reference sheet template
   - follow-up email
   - simple data-processing agreement (to be checked by a professional)
8. **Pilots.** One or two businesses the owner knows (e.g. Ti amo, MZ Beauty), at a discount, for a testimonial.
9. **Company.** Revive and rename the MB, and register for VAT if the accountant says so.

## Watch out
- With `.nojekyll`, everything on `main` is public. Keep `notes/` and `CLAUDE.md` off `main`.
- Never say "Anthropic certified" or imply a partnership (see `notes/ai-automation.md`).
- Next-session prompt: `notes/NEXT-PROMPT.md`.
