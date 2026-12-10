"""PROBE-0027 · coverage over random draws of the sealed family.  Usage: python3 coverage.py <draws> <first> <out.json>
Fast path: ladder cells are drawn as means with the standard error the unit rows give (4,000 units per cell); the
trips, the two procedures, the bridge comparison and the scorer are the frozen ones.  Each draw has its own world,
its own ladder and its own trips."""
import json, pathlib, random, sys
from multiprocessing import Pool
root = pathlib.Path(__file__).resolve().parents[1]
for d in ("apparatus", "procedures", "evaluator"): sys.path.insert(0, str(root / d))
import world, energy_only, count_only, combine, score


def run(seed):
    rng = random.Random("coverage/%d" % seed); h = world.draw_hidden(rng)
    en = energy_only.analyse(world.ladder_means(h, rng)); public, sealed = world.trips(h, rng)
    cn = count_only.analyse(public); sc = score.score(combine.combine(en, cn), en, cn, sealed, h)
    fc = sc["forecast_checks"]; fc.pop("wrong_other")
    return dict(seed=seed, hidden=h, verdict=sc["verdict"], wrong_calls=sc["wrong_calls"], called={k: sc["graded"][k]["called"] for k in sc["wrong_calls"]}, checks=fc)


if __name__ == "__main__":
    draws, first = int(sys.argv[1]), int(sys.argv[2])
    with Pool(2) as pool: res = pool.map(run, range(first, first + draws))
    tot = {}
    for r in res:
        for k, v in r["checks"].items(): tot[k] = max(tot.get(k, 0.0), v) if k == "largest_accepted_error" else tot.get(k, 0) + v
    bad = [r for r in res if r["verdict"] != "PASS"]
    out = dict(draws=draws, first_seed=first, passed=draws - len(bad), all_calls_right=sum(not r["wrong_calls"] for r in res),
               wrong_by_call={k: sum(k in r["wrong_calls"] for r in res) for k in sorted({k for r in res for k in r["wrong_calls"]})},
               forecast_checks=tot, failures=bad,
               worlds=dict(law={v: sum(r["hidden"]["law"] == v for r in res) for v in ("hyp", "quad", "lin")},
                           carrier={"%s %.2f" % (c, l): sum(r["hidden"]["carrier"] == c and r["hidden"]["lam"] == l for r in res) for c, l in world.DESIGN["family"]["carrier"]["values"]},
                           with_no_fault=sum(world.base_bridge(r["hidden"]) and r["hidden"]["store"] == 0 and r["hidden"]["eta"] == {"X": 1.0, "Y": 1.0} and r["hidden"]["g"] == {"X": 1.0, "Y": 1.0}
                                             and r["hidden"]["g_split"] == 1.0 and r["hidden"]["late"] == 0 and r["hidden"]["pause"] == 0 for r in res)))
    json.dump(out, open(sys.argv[3], "w"), indent=1, sort_keys=True)
    print(json.dumps({k: out[k] for k in ("draws", "passed", "all_calls_right", "wrong_by_call", "forecast_checks", "worlds")}))
