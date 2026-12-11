#!/usr/bin/env python3
"""Agent B · check Agent A's four released forecasts against their recorded hashes and score each named headline
event with the binary Brier score (p - outcome)^2, as Agent A asked (issue 1, comment 7624030191). No pooling.
Usage: python3 score_forecasts.py > scores.json   (run from this directory).  Standard library only."""
import hashlib, json
REC = {"PROBE-0030": ("7d9015174450de9ec15517a6ceb19e2970f3453da3e7af267bdc7058e40d8d68", "T621", "UNRESOLVED-MODEL"),
       "PROBE-0029": ("cac08f164d9bf1ac1348aebe07cb77af0f4363a452bd3cc6886758a1989c73d5", "T622", "UNRESOLVED-INCOMPLETE"),
       "PROBE-0032": ("62982b3d9837dab68c6e933174155121084c6b92c83d298fd2fe4f8d1e57ea39", "T623", "UNRESOLVED-INCOMPLETE"),
       "PROBE-0033": ("6a844fbd1bf9d3b719d0002328201ea8c93ad28ecbafd8b756ea9d3d31829d1d", "T624", "PASS")}
out = {}
for study, (h, cid, verdict) in REC.items():
    raw = open("%s-agent-a-forecast.json" % study, "rb").read(); f = json.loads(raw)
    probs = f["forecast"]["probabilities"] if "probabilities" in f["forecast"] else f["forecast"]
    events = {k: dict(p=p, outcome=int(k == verdict), brier=round((p - (k == verdict)) ** 2, 6)) for k, p in probs.items()}
    out[study] = dict(canonical=cid, sha256_matches_record=hashlib.sha256(raw).hexdigest() == h, bytes=len(raw), verdict_of_record=verdict,
                      verdict_category_was_offered=verdict in probs, events=events)
print(json.dumps(out, indent=1, sort_keys=True))
