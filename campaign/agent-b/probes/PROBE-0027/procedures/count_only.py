"""PROBE-0027 · the count-only procedure.  Reads trip descriptors and survey logs and nothing else: no energy record.
Usage: python3 count_only.py <trips.csv> <survey.csv.gz> <out.json>
Output per trip and species: the two stretches on each leg, the jump of the home dial at the turn, and a forecast of
carried count over home count at the reunion; and the calls that need no energy: reciprocity, mutual agreement, turn."""
import csv, gzip, json, sys
from common import DESIGN, fit

TOL, TR, TJ, DEG, MINP = DESIGN["tol_count"], DESIGN["tol_recip"], DESIGN["tol_jump"], DESIGN["degenerate"], 50


def read(trips_path, survey_path):
    public = {}
    for r in csv.DictReader(open(trips_path)):
        public[int(r["trip"])] = dict(trip=int(r["trip"]), n_out=int(r["n_out"]), n_back=int(r["n_back"]), split=r["split"] == "1",
                                      X=dict(turn_mark=int(r["turn_mark_X"])), Y=dict(turn_mark=int(r["turn_mark_Y"])))
    for r in csv.DictReader(gzip.open(survey_path, "rt")):
        public[int(r["trip"])][r["species"]].setdefault(r["log"], []).append((int(r["id"]), float(r["stamp"])))
    return [public[k] for k in sorted(public)]


def analyse(public):
    rows, acc, mut, jump = [], {(r, s): dict(recip=0.0, n=0) for r in ("grouped", "split") for s in "XY"}, 0.0, 0.0
    for rec in public:
        route, row = ("split" if rec["split"] else "grouped"), dict(trip=rec["trip"], n_out=rec["n_out"], n_back=rec["n_back"], split=rec["split"])
        for s in "XY":
            L = rec[s]
            if any(len(L.get(k, [])) < MINP for k in ("oh", "oc", "ph", "bh", "bc")):
                row[s] = dict(no_call="a survey log has fewer than %d receptions" % MINP); continue
            (al1, a1), (be1, b1), (alp, ap), (al2, a2), (be2, b2) = (fit(L[k]) for k in ("oh", "oc", "ph", "bh", "bc"))
            T1 = L["turn_mark"] + 0.5; jh = (al2 + a2 * T1) - (alp + ap * T1)
            A = acc[(route, s)]; A["n"] += 1; A["recip"] = max(A["recip"], abs(a1 / b1 - 1))
            G = acc[("grouped", s)]; G["n"] += 1; G["recip"] = max(G["recip"], abs(a2 / b2 - 1))
            jump = max(jump, abs(jh))
            if abs(1 - a2 * b2) < DEG:                              # no net stretch: the two return maps do not intersect
                fc = 2 / (a1 + a2) if (abs(a1 / a2 - 1) <= TOL and abs(jh) <= TJ) else None
            else:
                xr = (be2 + b2 * al2) / (1 - a2 * b2); fc = xr / (al2 + a2 * xr)
            row[s] = dict(a_out=a1, b_out=b1, a_back=a2, b_back=b2, jump=jh, forecast=fc, receptions=[len(L[k]) for k in ("oh", "oc", "ph", "bh", "bc")])
        if "no_call" not in row["X"] and "no_call" not in row["Y"]:
            if row["X"]["forecast"] and row["Y"]["forecast"]: mut = max(mut, abs(row["Y"]["forecast"] / row["X"]["forecast"] - 1))
            else: mut = max(mut, abs(row["X"]["a_out"] / row["Y"]["a_out"] - 1))
        rows.append(row)
    calls = {}
    for (r, s), A in acc.items():
        calls["reciprocity_%s_%s" % (r, s)] = "NO-TRIPS" if not A["n"] else "RECIPROCAL" if A["recip"] <= TR else "NOT-RECIPROCAL"
    calls["mutual_predicted"] = "AGREE" if mut <= TOL else "DISAGREE"
    calls["turn"] = "CONTINUOUS" if jump <= TJ else "JUMP"
    return dict(calls=calls, trips=rows)


if __name__ == "__main__":
    rep = analyse(read(sys.argv[1], sys.argv[2])); json.dump(rep, open(sys.argv[3], "w"), indent=1, sort_keys=True); print(rep["calls"])
