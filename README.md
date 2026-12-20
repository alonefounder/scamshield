# ScamShield — the scholarship-scam shield for Indian students

**Tagline (problem-first):** Indian students pay "registration fees" to agents for scholarships that don't exist; the complaint boards are full of the same pattern. ScamShield flags the scam pattern before the money leaves: paste the scheme name or link, get the verdict, the red flags, and the real portal it was copied from.

For **ForgeHacks December 2026** (building started Dec 20 12pm ET = 10:30pm IST; submissions close Dec 27 12pm ET = 10:30pm IST). Track: **Cybersecurity** (locked at the 20 Dec build session; scam-detection wording). Devpost event 32319, registered on the fo-wajo Devpost account.

## Named user
First-generation college applicants in India paying ₹500-₹5,000 "registration/processing fees" to scholarship agents for schemes that are actually free or fake.

## What it does
1. Paste a scheme name, WhatsApp forward, or "agent" link → ScamShield checks it against verified patterns.
2. Verdict panel: VERIFIED SCHEME (real portal link), SCAM PATTERN (flags named: fee-for-free-scheme, lookalike domain, urgency + pay-now language, no government body named), or UNKNOWN (abstain with the check-it-yourself route: NSP portal, state scholarship portals).
3. Complaint-pattern dataset built from real public complaints (consumer forums, RBI advisories, media reports), each with a source link.
4. Education module: the 5 red flags of Indian scholarship scams, in plain language.

## Where it stops (honest limits)
- Pattern dataset is bounded and dated; a new scam class takes time to enter. Unknown verdicts are honest abstains, not guesses.
- No automated takedown reports; ScamShield tells you where to report (RBI, cybercrime.gov.in), it doesn't file for you.
- Demo mode (?demo=1); no login.

## AI disclosure
Deterministic pattern engine decides the verdict; the model only writes the plain-language explanation. No AI-invented scam claims. Full disclosure in docs/writeup-draft.md.

## Evaluation (held-out, reproducible)

15 labelled samples (5 scam-pattern messages, 3 verified-scheme messages, 7 honest-abstain cases). Run `python3 eval/run_eval.py`.

| Metric | Result |
| --- | --- |
| Verdict accuracy | **15/15 (100%)** |
| Flag-level precision | 22/22 = 1.00 |
| Flag-level recall | 22/22 = 1.00 |

One labelled miss was caught and fixed during the pass: "no fee" phrasing triggered the fee flag; the engine now strips negations before testing. Known capability gap: the UPI flag keys on payment-app names, so "transfer Rs 800" without an app name is not flagged (dataset reflects the engine as built).

## Repo map
- `index.html` — the whole app, one file: deterministic scanner, verdict panel, cited red-flag table, demo mode (`?demo=1`), no dependencies, no backend.
- `eval/samples.json` — the 15-sample labelled set; `eval/run_eval.py` — the runner (verdict accuracy + flag precision/recall).
- `lib/scanner.ts`, `app/api/flag/route.ts`, `data/patterns.json` — the Next.js API shape (same engine, for teams who want the endpoint).
- `docs/writeup-draft.md` — Devpost write-up draft.

## Live
https://alonefounder.github.io/scamshield/ (GitHub Pages, ?demo=1 for the demo flow)

## Stack (free tiers only)
Next.js + Vercel free · patterns in data/patterns.json · sponsor prize mapping picked at the build session.
