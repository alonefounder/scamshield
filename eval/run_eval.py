#!/usr/bin/env python3
"""ScamShield held-out eval: verdict accuracy + flag-level precision/recall.
Run: python3 eval/run_eval.py  (reads eval/samples.json)"""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SAMPLES = json.loads((ROOT/"eval"/"samples.json").read_text())

KNOWN = [
 ("national scholarship portal","https://scholarships.gov.in/"),
 ("inspire","https://online-inspire.gov.in/"),
 ("ugc","https://www.ugc.gov.in/"),
 ("csir","https://csirhrdg.res.in/"),
 ("aicte","https://www.aicte-india.org/"),
]
REAL = (r"(^|\.)(gov\.in|nic\.in|scholarships\.gov\.in|online-inspire\.gov\.in|ugc\.gov\.in|csirhrdg\.res\.in|aicte-india\.org)$")

def lookalike(t):
    ds = re.findall(r"([a-z0-9-]+\.)+(?:com|in|org|net|info|xyz|online|site|app|co|gov)(?:[/\s)]|$)", t, re.I)
    for d in re.findall(r"[\w.-]+\.(?:com|in|org|net|info|xyz|online|site|app|co)\b", t, re.I):
        s = d.lower()
        if re.search(r"gov|sarkari|scholar|nsp|inspire|nic", s) and not re.search(REAL, s):
            return True
    return False

def scan(text):
    t = text.lower(); hits = set()
    tneg = re.sub(r"no (?:registration |processing |application )?fee|free(?: of cost)?|without (?:any )?fee|zero fee|no charge", " ", t)
    if re.search(r"fee|charge|rs ?\d{3,}|₹\s?\d{3,}", tneg) and re.search(r"scholarship|fellowship|stipend|apply", t): hits.add("fee-for-free-scheme")
    if lookalike(text): hits.add("lookalike-domain")
    if re.search(r"hurry|last|few slots|today|now|immediately|only", t) and re.search(r"pay|fee|slot", t): hits.add("urgency-pay-now")
    if re.search(r"agent|whatsapp|telegram|dm me|contact person", t) and not re.search(r"gov\.in|nic\.in|ministry|department", t): hits.add("no-issuer-named")
    if re.search(r"upi|gpay|phonepe|paytm", t): hits.add("upi-to-person")
    known = next((k for k,_ in KNOWN if k in t), None)
    if len(hits) >= 2: return "SCAM_PATTERN", hits
    if known and not hits: return "VERIFIED", hits
    return "UNKNOWN", hits

verdict_ok = 0; tp=fp=fn=0; misses=[]
for s in SAMPLES:
    v, flags = scan(s["text"])
    if v == s["expect"]: verdict_ok += 1
    else: misses.append((s["text"][:60], s["expect"], v, sorted(flags)))
    for f in set(s["expect_flags"]) | flags:
        if f in flags and f in s["expect_flags"]: tp += 1
        elif f in flags: fp += 1
        else: fn += 1
n = len(SAMPLES)
prec = tp/(tp+fp) if tp+fp else 1.0
rec = tp/(tp+fn) if tp+fn else 1.0
print(f"samples={n}")
print(f"verdict_accuracy={verdict_ok}/{n} = {verdict_ok/n:.0%}")
print(f"flag_precision={tp}/{tp+fp} = {prec:.2f}  flag_recall={tp}/{tp+fn} = {rec:.2f}")
if misses:
    print("misses:")
    for m in misses: print("  -", m)
sys.exit(0 if verdict_ok == n else 1)
