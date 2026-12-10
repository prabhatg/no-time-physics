"""Independent LAW-0047 audit from the two endpoint slopes on each leg.

No ray solver, routing implementation or forecast is imported. Use exact
fractions throughout. Zero is a common origin, absent from the issued pulses.
"""
from csv import DictReader
from fractions import Fraction as F
from itertools import product


def rows(name):
    with open(name + '.csv', newline='') as src:
        return list(DictReader(src))


def check(condition, *detail):
    if not condition:
        raise ValueError(detail)


def inputs():
    cases = {}
    for row in rows('cases'):
        key = row['case']
        check(key not in cases, 'duplicate case', key)
        cases[key] = tuple(int(row[k]) for k in ('D', 'M', 'slow', 'gate'))
    wanted = set(product([2], [9, 12, 15], [0, 1], [0, 1])) | {(3, 12, 0, 0)}
    check(len(cases) == len(wanted) and set(cases.values()) == wanted, 'case coverage')
    pulses = {}
    for row in rows('pulses'):
        key = (row['case'], row['way'], int(row['i']))
        check(key not in pulses, 'duplicate signal', key)
        check(row['received'] in ('0', '1'), 'bad receipt flag', key)
        pulses[key] = (*[None if row[k] == '-' else F(row[k])
                         for k in ('release', 'physical', 'stamp')], int(row['received']))
    return cases, pulses


def audit():
    cases, pulses = inputs()
    observed = {}
    total = len(pulses)
    late = 0
    for case, parameters in cases.items():
        D, M, slow, gate = parameters
        H = 10*M
        X = (8 if D == 2 and not slow else 6)*M
        reach = (3 if D == 2 else 4)*M
        # The signal that reaches the turn left home at H/2 - reach.
        # The one sent back at the turn reaches home at H/2 + reach.
        # Interpolate between endpoint and turn on each straight leg.
        early, turn, later = H//2 - reach, X//2, H//2 + reach
        stamp_series = []
        outward = []
        for way, sent, receiver in [('H2X', H, X), ('X2H', X, H)]:
            stamps = []
            delivered = 0
            for i in range(1, sent+1):
                key = case, way, i
                release, physical, stamp, flag = pulses.pop(key)
                # Two fixed registers add nonnegative waits. Neither is
                # allowed to substitute a different M into its program.
                if way == 'H2X':
                    wait = max(0, min(i, F(120-i, 9))) if gate else 0
                    d = i + wait
                    if d > H:
                        a = z = None
                    else:
                        a = F(turn, early)*d if d <= early else X - F(turn, later)*(H-d)
                        z = a
                else:
                    d = i
                    a = F(later, turn)*i if i <= turn else H - F(early, turn)*(X-i)
                    z = max(a, min(3*i, 96+F(i, 3))) if gate else a
                expected = d, a, z, int(z is not None and z <= receiver)
                check((release, physical, stamp, flag) == expected, 'pulse mismatch', key, expected)
                if i == 1:
                    outward.append(physical/release)
                if flag:
                    check(delivered == i-1 and (not stamps or stamps[-1] < stamp), 'order', key)
                    delivered += 1
                stamps.append(stamp)
            late += sent - delivered
            stamp_series.append(stamps)
        observed[parameters] = stamp_series
        # Use only the first raw pulse at each physical interface, independent
        # of the stamp behind the store. The product cancels display scaling.
        forward, backward = outward
        check(forward*backward == D*D, 'outward slope product', case)
        depart, arrive = turn/forward, turn*backward
        check((arrive-depart)/2 == reach and arrive+depart == H, 'turn reconstruction', case)
    check(not pulses, 'extra pulse keys', list(pulses)[:5])
    direct = observed[3, 12, 0, 0]
    copies = {p for p, v in observed.items() if v == direct}
    check(copies == {(2, 12, 1, 1), (3, 12, 0, 0)}, 'public stamp match', copies)
    print('Affine audit verified', total, 'issued signals in', len(cases),
          'cases, including', late, 'missed by reunion.')
    print('Only the nominal slow gated and the direct D=3 routes match both public records.')
    print('Physical slopes recovered the squared energy factor and the surveyed reach in every case.')


if __name__ == '__main__':
    audit()
