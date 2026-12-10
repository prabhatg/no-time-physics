"""Exact arithmetic challenge: material lag versus conventional phase-reader lag."""
from fractions import Fraction as F
from itertools import accumulate, product


def response(samples, r, g):
    state = F(0)
    for sample in samples:
        state = r * state + (1-r) * sample
        yield (1-g) * sample + g * state


def phase_paths(drive, r, g):
    # Phase built from filtered material increments, with an ideal reader.
    material = list(accumulate(response(drive, r, g)))
    # Instantaneous material phase, read by an instrument with a direct
    # path and a relaxing path. The filter here acts on accumulated phase.
    instrument = list(response(accumulate(drive), r, g))
    return material, instrument


def contrast(m, tail, r, g):
    drive = [1]*m + [-1]*m + [0]*tail
    return 2 * phase_paths(drive, r, g)[0][-1]


if __name__ == "__main__":
    tested = 0
    for length in range(1, 7):
        for drive in product((-1, 0, 1), repeat=length):
            for r, g in [(F(4,5), F(4,25)), (F(1,2), F(1)), (F(9,10), F(1,10))]:
                material, instrument = phase_paths(drive, r, g)
                assert material == instrument
                tested += 1
    print(f"{tested} exact comparisons matched at every marker")
    r, g = F(4,5), F(4,25)
    for m in (7, 32):
        prompt = contrast(m, 0, r, g)
        late = contrast(m, 8, r, g)
        assert late == r**8 * prompt
        print(f"m={m}: prompt/D={float(prompt):.6f}, after 8 markers/D={float(late):.6f}")
    # Inject an independent known phase step downstream of the material,
    # upstream of the suspected readout filter. Compare first marker.
    observed = next(response([1], r, g))
    assert 1-observed == r*g
    print(f"downstream unit step: ideal=1, lagging reader={float(observed):.3f}")
