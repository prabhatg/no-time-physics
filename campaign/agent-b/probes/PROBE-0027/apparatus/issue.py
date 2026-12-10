"""PROBE-0027 · issue the complete record once.  Standard library only.
Usage: python3 issue.py <hidden.json> <seed hex> <public dir> <sealed dir>
Public parts: ladder.csv.gz (energy records), trips.csv and survey.csv.gz (count records).
Sealed parts: reunion.csv (reunion counts and the fault labels of each trip).  The hidden world stays where it is."""
import csv, gzip, json, pathlib, random, sys
import world


def write(hidden, seed, pub, sealed):
    pub, sealed = pathlib.Path(pub), pathlib.Path(sealed); pub.mkdir(parents=True, exist_ok=True); sealed.mkdir(parents=True, exist_ok=True)
    with gzip.GzipFile(pub / "ladder.csv.gz", "wb", mtime=0) as raw:
        import io
        f = io.TextIOWrapper(raw, newline=""); w = csv.writer(f, lineterminator="\n")
        w.writerow(["state", "n", "route", "unit", "steps", "remainder", "carrier", "partner", "mount", "status"])
        w.writerows(world.ladder_units(hidden, random.Random("%s/ladder" % seed))); f.flush()
    public, hid = world.trips(hidden, random.Random("%s/trips" % seed))
    with open(pub / "trips.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["trip", "n_out", "n_back", "split", "turn_mark_X", "turn_mark_Y"])
        w.writerows([r["trip"], r["n_out"], r["n_back"], int(r["split"]), r["X"]["turn_mark"], r["Y"]["turn_mark"]] for r in public)
    with gzip.GzipFile(pub / "survey.csv.gz", "wb", mtime=0) as raw:
        import io
        f = io.TextIOWrapper(raw, newline=""); w = csv.writer(f, lineterminator="\n"); w.writerow(["trip", "species", "log", "id", "stamp"])
        for r in public:
            for s in "XY":
                for log in ("oh", "oc", "ph", "bh", "bc"):
                    w.writerows([r["trip"], s, log, i, "%.6f" % st] for i, st in r[s][log])
        f.flush()
    with open(sealed / "reunion.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["trip", "species", "carried", "home", "returned", "late", "pause"])
        w.writerows([h["trip"], s, "%.6f" % h[s]["carried"], "%.6f" % h[s]["home"], int(h[s]["returned"]), h["late"], h["pause"]] for h in hid for s in "XY")


if __name__ == "__main__":
    write(json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3], sys.argv[4])
