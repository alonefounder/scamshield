# ScamShield — the scholarship-scam shield for Indian students

**Tagline (problem-first):** Indian students pay "registration fees" to agents for scholarships that don't exist; the complaint boards are full of the same pattern. ScamShield flags the scam pattern before the money leaves: paste the scheme name or link, get the verdict, the red flags, and the real portal it was copied from.

For **ForgeHacks December 2026** (building started Dec 20 12pm ET = 10:30pm IST; submissions close Dec 27 12pm ET = 10:30pm IST). Track: Cybersecurity (scam-detection wording). Devpost event 32319, registered on the fo-wajo Devpost account.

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

## Stack (free tiers only)
Next.js + Vercel free · patterns in data/patterns.json · sponsor prize mapping picked at the build session.
