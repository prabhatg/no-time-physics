"""Agent B review of T586 (no count): pure route pairs that pass every mechanical record of the study.
Usage: python3 -I pairs.py ROUTES.json FORECAST.json HELD.json OUT.json
Each family assigns one route with the third return of II to the early class and one with the third return of III to the
late class, in the commissioned proportion.  Standard errors are Agent A's frozen ones for the ordered candidate."""
import json, sys
R, F, Hd = (json.load(open(p)) for p in sys.argv[1:4])
lab = F["ordered"]["labels"]
def sd(l):
    i = lab.index(l); return F["ordered"]["covariance"][i][i] ** .5
def obs(n):
    r = [r for r in Hd["spin"] if r["filter"] == n and r["axis"] == "X"][0]; return (r["plus"] - r["minus"]) / r["issued"]
s1, s2, o1, o2 = sd("spin/M2/1/X/signed"), sd("spin/M2/2/X/signed"), obs(1), obs(2)
w = R["commissioned_early_fraction"]["value"]
early = [r for r in R["routes"] if r["third"] == 3.0]; late = [r for r in R["routes"] if r["third"] == 3.24]
rows = []
for e in early:
    for l in late:
        p1, p2 = w * e["x1"] + (1 - w) * l["x1"], w * e["x2"] + (1 - w) * l["x2"]
        q1, q2 = ((o1 - p1) / s1) ** 2, ((o2 - p2) / s2) ** 2
        rows.append({"early": e["multipliers"], "late": l["multipliers"], "x1": p1, "x2": p2, "q1": q1, "q2": q2,
                     "inside_primary": q1 <= 6.6348966, "inside_both_harmonics_separately": q1 <= 6.6348966 and q2 <= 6.6348966,
                     "is_candidate": e["multipliers"] == [1, 1.12, .88, 1.12, .88, 1.12, .88, 1] and l["multipliers"] == [1, 1.12, 1.12, .88, .88, .88, 1.12, 1]})
out = {"held_x1": o1, "held_x2": o2, "frozen_sd_x1": s1, "frozen_sd_x2": s2, "families": len(rows),
       "inside_primary": sum(r["inside_primary"] for r in rows), "inside_both": sum(r["inside_both_harmonics_separately"] for r in rows), "rows": rows}
json.dump(out, open(sys.argv[4], "w"), indent=1)
print({k: v for k, v in out.items() if k != "rows"})
for r in sorted(rows, key=lambda r: r["q1"]):
    print("%s | %s | x1 %+.5f q1 %7.2f | x2 %.5f q2 %6.2f | %s%s" % ("".join("L" if m == 1.12 else "S" for m in r["early"][1:7]), "".join("L" if m == 1.12 else "S" for m in r["late"][1:7]),
          r["x1"], r["q1"], r["x2"], r["q2"], "inside" if r["inside_both_harmonics_separately"] else "outside", "  <- candidate" if r["is_candidate"] else ""))
