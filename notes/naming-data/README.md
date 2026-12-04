# Naming data (rounds 1–14, saved 2026-12-04)

- `shown.txt`: every name shown to the owner on a board (rounds 1–15), one per line, lower case. Never show these again; add each new round's names.
- `taken.txt`: names checked and taken on at least one of .com, .ai or .lt (rounds 11–14 checked .com; rounds 1–10 checked only .ai and .lt). Skip them.
- `free-unshown.txt`: names free on .com, .ai and .lt (DNS + DOMREG, not Hostinger-confirmed) that were never shown, with the root word, sorted by length. Mostly weak; mine the short ones.
- `check3.py`: `python3 check3.py cands.json out.json`. cands.json is `{name: root}`. It checks .com, then .ai for the .com-free names (DNS over HTTPS: dns.google and cloudflare-dns.com, NS query; NXDOMAIN = free), then .lt for those (DOMREG API). DNS "free" can be wrong, so confirm every shown name at Hostinger (`domains_availability_check`).
- `checkAL.py`: `python3 checkAL.py cands.json out.json` (run next to `check3.py`). Checks .ai and .lt for every name, then .com for those free on both. Use it when .com may be taken.
- `rdap.py`: `python3 rdap.py names.txt out.json`. Checks .com at the Verisign registry (RDAP; 404 = free). Use it instead of the DNS .com check: DNS showed ~58% false "free" in round 15; RDAP matched Hostinger 100/100.
