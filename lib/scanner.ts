// ScamShield pattern engine (scaffold). Deterministic; the model only explains the verdict.
import data from "@/data/patterns.json";

export interface ScanResult {
  verdict: "VERIFIED_SCHEME" | "SCAM_PATTERN" | "UNKNOWN";
  flags: { flag: string; text: string; source: string }[];
  reason: string;
  handoff: string;
}

const KNOWN = [
  { name: "national scholarship portal", portal: "https://scholarships.gov.in/" },
  { name: "inspire", portal: "https://online-inspire.gov.in/" },
  { name: "ugc", portal: "https://www.ugc.gov.in/" },
  { name: "csir", portal: "https://csirhrdg.res.in/" },
];

export function scan(text: string): ScanResult {
  const t = text.toLowerCase();
  const hits = data.red_flags.filter(f => {
    if (f.flag === "fee-for-free-scheme") return /(fee|charge|rs ?\d{3,}|₹\s?\d{3,})/.test(t) && /(scholarship|fellowship|stipend|apply)/.test(t);
    if (f.flag === "urgency-pay-now") return /(hurry|last|few slots|today|now|immediately)/.test(t);
    if (f.flag === "no-issuer-named") return /(agent|whatsapp|telegram|dm me)/.test(t);
    if (f.flag === "upi-to-person") return /(upi|gpay|phonepe|paytm)/.test(t);
    return false;
  });
  const known = KNOWN.find(k => t.includes(k.name.split(" ")[0]));
  if (hits.length >= 2) return { verdict: "SCAM_PATTERN", flags: hits, reason: `${hits.length} scam red flags found in this message.`, handoff: "Report at cybercrime.gov.in; never pay before verifying on the official portal." };
  if (known && hits.length === 0) return { verdict: "VERIFIED_SCHEME", flags: [], reason: `Matches a known scheme. Apply only through ${known.portal}`, handoff: "" };
  if (hits.length === 1) return { verdict: "UNKNOWN", flags: hits, reason: "One red flag found, not enough to call it a scam. Verify before paying.", handoff: `Check the name on scholarships.gov.in first. Never pay a fee for a government scholarship.` };
  return { verdict: "UNKNOWN", flags: [], reason: "No known pattern or scheme matched. We do not guess.", handoff: `Search the scheme name on scholarships.gov.in; if it is not there, treat it as unverified.` };
}
