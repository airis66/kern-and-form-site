# Prompt: build session (tomorrow)

Before starting, connect Hostinger at claude.ai/customize/connectors (connectors load when a session starts). Then paste this into a new Claude Code session on `airis66/kern-and-form-site`:

---

Start building my AI automation side hustle.

Setup:
1. Run `git fetch origin 'refs/heads/claude/*:refs/remotes/origin/claude/*'`.
2. Start from the newest claude/* branch that has notes/HANDOFF.md. It should include notes/naming.md with my final pick; if none does, use `claude/trusting-mendel-32txnc`.
3. Read CLAUDE.md, then notes/HANDOFF.md, notes/teardown.md, notes/ai-automation.md and notes/naming.md.

Context: my main focus is Trading and Signeda; don't touch them. Posters (Wallbird) are stopped and the bookstore is on hold. I love the current site design, so it stays: only the name, branding and copy change.

In this order:
1. Name: confirm my pick from notes/naming.md ("Final pick"). If I haven't picked yet, run notes/FINAL-PICK-PROMPT.md first. The final five are Emerai, Emeral, Ametist, Obsid and Amberdesk.
2. Teardown (notes/teardown.md) with the Hostinger tools:
   - List my domains and subscriptions.
   - kernandform.co.uk, .de and .lt: remove the DNS records that point at GitHub Pages, and the ImprovMX MX records on .de.
   - All four kernandform domains: turn off auto-renew.
   - List the Hostinger email and any other Kern & Form subscriptions for me to decide on.
   - Keep kernandform.com serving the site until the new domain works.
   - Show me each change before you make it. If the Hostinger tools aren't connected, give me the exact hPanel clicks instead.
   - Then tell me which GitHub repos to delete myself, and list the old branches so I can say which ones go.
3. Continue HANDOFF.md from step 2: my course and certificate checklist, Claude Pro and self-setup, the new domain (I buy it), website rebrand, company and tax, sales kit, pilots.

Rules: one step at a time. After each step: short report, update the notes, commit, push, and wait for my go-ahead. Ask before anything that costs money, sends email, deletes or cancels. Never put notes/ or CLAUDE.md on main.

---
