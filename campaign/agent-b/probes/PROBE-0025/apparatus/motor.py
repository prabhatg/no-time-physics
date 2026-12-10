"""PROBE-0025 apparatus.  Standard library only.

The LAW-0039 motor (A four teeth, B six teeth, contact energy V = min_k (3 i - 2 j - 12 k)^2, tokens 14 and 11, fuel 17
and 25) with three registers on clock B and a coupling law between B's events and those registers:

  C (7 teeth) and E (5 teeth) are meant to advance in the event of every accepted advance of B;
  F (11 teeth) is meant to advance in the event of every refused request of B.

A unit's history uses per-event probabilities only: which clock is asked, whether the contact is switched (only where
the contact energy is zero), whether the unit stops.  No duration, rate, speed or shared tick exists.  Two independent
streams of uniform numbers are consumed: one for the history, one for the coupling faults, so a history does not depend
on the coupling law.
"""
TA, TB, TC, TE, TF = 4, 6, 7, 5, 11
P, QA, QB, FA, FB = 12, 14, 11, 17, 25
LAWS = ("ideal", "independent", "common", "burst", "locked", "slip")


def _v(i, j):
    x = 3 * i - 2 * j
    return min((x - P * k) ** 2 for k in range(-3, 4))


VT = [[_v(i, j) for j in range(TB)] for i in range(TA)]


def simulate(hist, fault, gen, law, par):
    """One unit.  hist and fault are zero-argument callables returning uniform numbers in [0, 1).

    gen: pb_lo, pb_hi (request to B with a probability drawn once per unit), stop (per request), remove and restore
    (per boundary at zero contact energy).  Returns (public, labels, ledger)."""
    pb = gen["pb_lo"] + (gen["pb_hi"] - gen["pb_lo"]) * hist()
    stop, remove, restore = gen["stop"], gen["remove"], gen["restore"]
    q = par.get("q", 0.0); u_, v_ = par.get("u", 0.0), par.get("v", 1.0); rho = par.get("rho", 0.0)
    s_, kappa, qf = par.get("s", 0.0), par.get("kappa", 0.0), par.get("qf", 0.0)
    a = b = 0; fa, fb = FA, FB; wa = wb = 0; ra = rb = 0
    cc = ce = cf = 0                      # register advances
    on = True; engaged = True; dropped = False; slipping = False
    n = 0; wbits = 0; obits = 0; off_db = 0; n_int = 0; n_drop = 0
    miss_c = miss_e = miss_f = slips = 0
    while fa > 0 or fb > 0:
        i, j = a % TA, b % TB
        if VT[i][j] == 0:
            x = hist()
            if on:
                if x < remove:
                    on = False; n_int += 1
                    if law == "locked":
                        dropped = fault() < rho
                        n_drop += dropped
            elif x < restore:
                on = True; dropped = False
        if fa > 0 and fb > 0:
            is_b = hist() < pb
        else:
            is_b = fb > 0
        if not on:
            obits |= 1 << n
        if is_b:
            wbits |= 1 << n
            dv = (VT[i][(j + 1) % TB] - VT[i][j]) if on else 0
            fb -= 1
            if dv <= QB:
                b += 1; wb += QB - dv; slipping = False
                if not on:
                    off_db += 1
                mc = me = False
                if law == "independent":
                    mc = fault() < q; me = fault() < q
                elif law == "common":
                    mc = me = fault() < q
                elif law == "burst":
                    x = fault()
                    if engaged:
                        if x < u_:
                            engaged = False
                    elif x < v_:
                        engaged = True
                    mc = me = not engaged
                elif law == "locked":
                    mc = me = dropped
                if mc:
                    miss_c += 1
                else:
                    cc += 1
                if me:
                    miss_e += 1
                else:
                    ce += 1
            else:
                rb += 1; wb += QB
                if law == "slip":
                    slipping = fault() < (kappa if slipping else s_)
                else:
                    slipping = False
                if slipping:
                    cc += 1; ce += 1; slips += 1
                elif law != "ideal" and fault() < qf:
                    miss_f += 1
                else:
                    cf += 1
        else:
            dv = (VT[(i + 1) % TA][j] - VT[i][j]) if on else 0
            fa -= 1
            if dv <= QA:
                a += 1; wa += QA - dv
            else:
                ra += 1; wa += QA
        n += 1
        if hist() < stop:
            break
    public = (a % TA, b % TB, fa, fb, wa, wb)
    labels = (cc % TC, ce % TE, cf % TF)
    ledger = dict(a=a, b=b, ra=ra, rb=rb, n=n, wbits=wbits, obits=obits, off_db=off_db, n_int=n_int, n_drop=n_drop,
                  miss_c=miss_c, miss_e=miss_e, miss_f=miss_f, slips=slips)
    return public, labels, ledger
