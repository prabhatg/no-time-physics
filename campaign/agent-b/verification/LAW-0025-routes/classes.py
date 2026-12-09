"""Agent B review of T586 (no count): the spin reading of a route is fixed by the multiset of (running long-minus-short count,
next flight) pairs, up to time reversal.  Usage: python3 -I classes.py ROUTES.json"""
import json, sys
R = json.load(open(sys.argv[1]))["routes"]


def signature(m):
    count, pairs = 0, []
    for x in m[1:7]:
        step = 1 if x == 1.12 else -1
        pairs.append((count, step))
        count += step
    return tuple(sorted(pairs))


def reverse(m):
    return [m[0]] + m[1:7][::-1] + [m[7]]


classes = {}
for r in R:
    classes.setdefault(min(signature(r["multipliers"]), signature(reverse(r["multipliers"]))), []).append(r)
single = all(len({round(r["x1"], 12) for r in g}) == 1 and len({round(r["x2"], 12) for r in g}) == 1 for g in classes.values())
print("%d routes, %d classes, %d distinct fundamental readings, every class single-valued at both harmonics: %s"
      % (len(R), len(classes), len({round(r["x1"], 9) for r in R}), single))
sys.exit(0 if single and len(classes) == len({round(r["x1"], 9) for r in R}) else 1)
