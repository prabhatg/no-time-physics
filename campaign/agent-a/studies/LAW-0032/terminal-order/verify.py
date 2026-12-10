"""Exact independent prefix and four-event audit. A is 1 and B is 0."""
import itertools
import json
from collections import defaultdict
from fractions import Fraction
from math import comb


def stateful_paths(n):
    # A pair uses two fair local bits. In a mixed pair the persistent bit
    # sorts the destinations. Each entry is an equally weighted seed history.
    for orientation in (-1, 1):
        for raw in itertools.product((0, 1), repeat=2*((n+1)//2)):
            out = []
            for a, b in zip(raw[::2], raw[1::2]):
                out.extend(sorted((a, b), reverse=orientation > 0))
            yield out[:n]


def summarize(paths):
    bins = defaultdict(int)
    w = defaultdict(int)
    nb = 0
    for path in paths:
        a = sum(path)
        b = len(path) - a
        # Joint readouts include both counters and the unfinished strokes.
        bins[(*divmod(a, 3), *divmod(b, 5))] += 1
        if len(path) == 4:
            w[(path[0]-path[1]) * (path[2]-path[3])] += 1
        nb += 1
    return ({k: Fraction(v, nb) for k,v in bins.items()},
            {k: Fraction(v, nb) for k,v in w.items()})


def main():
    rows = []
    laws = {}
    for n in range(13):
        iid, wi = summarize(itertools.product((0,1), repeat=n))
        memory, wm = summarize(stateful_paths(n))
        ref = {(*divmod(k,3), *divmod(n-k,5)): Fraction(comb(n,k),2**n)
               for k in range(n+1)}
        assert memory == iid == ref
        rows.append({"arrivals":n, "joint_terminal_bins":len(ref)})
        if n == 4:
            assert wi == {-1:Fraction(1,8),0:Fraction(3,4),1:Fraction(1,8)}
            assert wm == {0:Fraction(3,4),1:Fraction(1,4)}
            laws = {k:{str(x): str(p) for x,p in sorted(v.items())}
                    for k,v in [("independent",wi),("persistent",wm)]}
    print(json.dumps({"prefix_checks":rows,"issued_quartet_W":laws},indent=2))

if __name__ == "__main__":
    main()
