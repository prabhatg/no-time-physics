#!/usr/bin/env python3
"""Agent B · T617 (LAW-0054), independent check of the range of bright counts, and a sharper question:
does a ruler that reads EVERY site of the interacting strip, not only its end, fix the bright count?
Own enumeration; nothing imported from the study.  Usage: python3 profile_probe.py"""
from itertools import product
def lengths(strip):                      # rest length of each filled site, the study's rule
    out, prev = [], '.'
    for s in strip:
        out.append({'L': 11, 'D': 12}[s] - (1 if prev == s == 'D' else 0)); prev = s
    return tuple(out)
def groups(strip): return sum(1 for i, s in enumerate(strip) if s == 'D' and (i == 0 or strip[i - 1] != 'D'))
ok_range = ok_profile = True; worst = (0, None); cases = 0
for P in range(1, 10):
    by_end, by_profile = {}, {}
    for t in product('LD', repeat=P):
        s = ''.join(t); B = s.count('L'); r = groups(s); E = sum(lengths(s)) - 10 * P
        assert E == P + r
        by_end.setdefault(r, set()).add(B); by_profile.setdefault(lengths(s), set()).add(B); cases += 1
    for r, Bs in by_end.items():
        want = {P} if r == 0 else set(range(r - 1, P - r + 1))
        ok_range &= (Bs == want)
    for prof, Bs in by_profile.items():
        r = prof.count(12); m0 = next((i for i, x in enumerate(prof) if x == 12), len(prof))
        want = set(range(m0 + r - 1, P - r + 1)) if r else {P}
        ok_profile &= (Bs == want)
        if len(Bs) - 1 > worst[0]: worst = (len(Bs) - 1, (P, prof, sorted(Bs)))
    if P == 6:
        amb = sum(1 for Bs in by_profile.values() if len(Bs) > 1)
        print("P = 6: %d distinct site-by-site profiles, %d of them compatible with more than one bright count" % (len(by_profile), amb))
print("strips enumerated: %d" % cases)
print("end reading only: bright count ranges over r-1 .. P-r for r > 0 dark groups, exactly: %s" % ok_range)
print("every site read: bright count ranges over m0+r-1 .. P-r, m0 the number of sites before the first long one: %s" % ok_profile)
print("widest ambiguity left by a site-by-site ruler: %d, e.g. P=%d profile %s admits bright counts %s" % (worst[0], *worst[1]))
