"""PROBE-0029 · the scorer.  Standard library only.  To be frozen before any measured value is transcribed.
Usage: python3 score.py <design.json> <readings.json> <score.json>

readings.json: {"rows": [{"id", "class": jump|resonator|laser|ramsey, "sector", "role": primary|apart|control,
   "observable": signed_current|count|phase, "process": continuous_jump|stepped|inertial|interrogated, "entangled": bool,
   "u2", "s_ln_u2",                         fractional variance of the count in the window, and the standard uncertainty of its log
   "S", "S_kind", "s_ln_S",                 entropy produced in the window in units of k; kind exact|lower|upper
   "M", "M_kind", "s_ln_M",                 independent quanta or probes in the window (m x M_shot for ramsey)
   "m", "M_shot",                           ramsey only: spans and probes per span
   "q", "q_kind", "q_independent": bool, "s_ln_q",   coherence number, its kind exact|lower|upper, and whether it was counted independently of the u2 record
   "count_mapping_registered": bool}]}      whether the mapping from the published instability to the variance of a count was registered at stage 1
A missing number leaves the floors that need it unscored for that row.  A row without a registered count mapping is never
conclusive.  For an entangled row the B2 product is an independent-probe comparator, not a floor (Agent A's review)."""
import json, math, sys


def judge(product, floor, s, kind, L):
    """status of one row against one floor, honouring the kind of resource accounting."""
    if product is None or s is None or s <= 0: return dict(product=product, status="unscored")
    z = math.log(product / floor) / s
    if kind == "mixed": status = "inconclusive (bounds of opposite direction in one product)"
    elif z < -L: status = "below" if kind in ("exact", "upper") else "inconclusive (lower-bound resource cannot establish a violation)"
    else: status = "not below" if kind in ("exact", "lower") else "inconclusive (upper-bound resource cannot establish a pass)"
    return dict(product=product, ratio_to_floor=product / floor, z=z, status=status)


def combine(*kinds):
    """kind of a product of bounded factors: exact if all exact; upper or lower if every bounded factor points that way; mixed otherwise."""
    k = {x for x in kinds if x != "exact"}
    return "exact" if not k else k.pop() if len(k) == 1 else "mixed"


def q2(*s):
    return None if any(x is None for x in s) else math.sqrt(sum(x * x for x in s))


def score(design, rows):
    L = design["limit"]; F = design["floors"]; out = dict(limit=L, registered=len(rows), rows={}); R = []
    for r in rows:
        u2 = r.get("u2"); e = dict(cls=r["class"], role=r.get("role", "primary"), entangled=bool(r.get("entangled")), floors={})
        # B1: reported for every row with an entropy; in domain only for a signed current of a continuous-time jump process
        b1 = u2 * r["S"] if u2 is not None and r.get("S") is not None else None
        j = judge(b1, F["B1"]["floor"], q2(r.get("s_ln_u2"), r.get("s_ln_S")), r.get("S_kind", "exact"), L)
        j["in_domain"] = r.get("observable") == "signed_current" and r.get("process") == "continuous_jump"; e["floors"]["B1"] = j
        # B2: independent probes, q counted independently
        c = F["B2"]["floor_by_class"].get(r["class"]); ok = u2 is not None and r.get("M") is not None and r.get("q") is not None and c is not None
        b2 = u2 * r["M"] * r["q"] ** 2 if ok else None
        j = judge(b2, c, q2(r.get("s_ln_u2"), r.get("s_ln_M"), None if r.get("s_ln_q") is None else 2 * r["s_ln_q"]), combine(r.get("M_kind", "exact"), r.get("q_kind", "exact")), L) if c is not None else dict(product=None, status="unscored")
        j["in_domain"] = c is not None and not e["entangled"] and bool(r.get("q_independent")); j["q_independent"] = bool(r.get("q_independent"))
        if e["entangled"]: j["note"] = "independent-probe comparator, outside this row's B2 domain; not a floor the entangled device is held to"
        e["floors"]["B2"] = j
        # B3: ramsey only
        if r["class"] == "ramsey" and u2 is not None and r.get("m") and r.get("M_shot") and r.get("q") is not None:
            b3 = u2 * r["m"] * r["M_shot"] ** 2 * r["q"] ** 2
            j = judge(b3, F["B3"]["floor"], q2(r.get("s_ln_u2"), None if r.get("s_ln_M") is None else 2 * r["s_ln_M"], None if r.get("s_ln_q") is None else 2 * r["s_ln_q"]), combine(r.get("M_kind", "exact"), r.get("q_kind", "exact")), L)
            j["in_domain"] = bool(r.get("q_independent"))
        else: j = dict(product=None, status="unscored", in_domain=False)
        e["floors"]["B3"] = j
        dom = [k for k, v in e["floors"].items() if v.get("in_domain") and v["status"] in ("below", "not below")]
        e["count_mapping_registered"] = bool(r.get("count_mapping_registered"))
        e["conclusive"] = e["role"] == "primary" and bool(dom) and e["count_mapping_registered"]; e["below_in_domain"] = [k for k in dom if e["floors"][k]["status"] == "below"]
        out["rows"][r["id"]] = e; R.append(dict(e, id=r["id"]))
    prim = [r for r in R if r["role"] == "primary"]; con = [r for r in prim if r["conclusive"]]; classes = sorted({r["cls"] for r in con})
    fails = [(r["id"], k) for r in con for k in r["below_in_domain"]]
    cm = [r for r in prim if r["count_mapping_registered"]]
    sep1 = [r["id"] for r in cm if r["cls"] in ("resonator", "laser") and r["floors"]["B1"]["status"] == "below" and r["floors"]["B2"]["status"] == "not below" and r["floors"]["B2"]["in_domain"]]
    sep1_inconclusive = [r["id"] for r in cm if r["cls"] in ("resonator", "laser") and r["floors"]["B1"]["status"] == "below" and r["floors"]["B2"]["status"].startswith("inconclusive")]
    sep2 = [r["id"] for r in cm if r["cls"] == "ramsey" and r["entangled"] and r["floors"]["B2"]["status"] == "below" and r["floors"]["B3"]["status"] == "not below" and r["floors"]["B3"]["in_domain"]]
    if len(con) < design["minimum_conclusive_rows"] or len(classes) < design["minimum_classes"]:
        verdict = "UNRESOLVED-INCOMPLETE: %d conclusive primary rows in %d classes" % (len(con), len(classes))
    elif fails: verdict = "FAIL-TRANSFER: %d row-floor pairs below a floor in its own domain" % len(fails)
    elif not (sep1 and sep2): verdict = "UNRESOLVED-NO-SEPARATION: B1 from B2 %s, B2 from B3 %s" % ("shown" if sep1 else "not shown", "shown" if sep2 else "not shown")
    else: verdict = "PASS: no row below a floor in its own domain among %d conclusive rows; both separations shown" % len(con)
    out.update(verdict=verdict, primary_registered=len(prim), conclusive=[r["id"] for r in con], classes=classes, fails=fails, separation_B1_from_B2=sep1, separation_B1_from_B2_with_inconclusive_comparator=sep1_inconclusive, separation_B2_from_B3=sep2,
               not_conclusive=[r["id"] for r in prim if not r["conclusive"]], apart={r["id"]: {k: v.get("ratio_to_floor") for k, v in r["floors"].items()} for r in R if r["role"] != "primary"})
    return out


if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); o = score(d, json.load(open(sys.argv[2]))["rows"]); json.dump(o, open(sys.argv[3], "w"), indent=1, sort_keys=True); print(o["verdict"])
