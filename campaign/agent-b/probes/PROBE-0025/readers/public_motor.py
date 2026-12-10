"""PROBE-0025 reader side: the public LAW-0039 motor, written separately from the apparatus.  Standard library only.

Replays a published request order and contact schedule and returns what the motor did.  It knows nothing about the
registers or the coupling law.  Bit k of `wbits` set: request k goes to B.  Bit k of `obits` set: the contact is off
while request k is processed."""
TEETH_A, TEETH_B, PERIOD = 4, 6, 12
TOKEN_A, TOKEN_B, FUEL_A, FUEL_B = 14, 11, 17, 25


def energy(i, j):
    x = 3 * (i % TEETH_A) - 2 * (j % TEETH_B)
    best = None
    for k in (-3, -2, -1, 0, 1, 2, 3):
        y = (x - PERIOD * k) ** 2
        if best is None or y < best:
            best = y
    return best


def replay(n, wbits, obits):
    a = b = 0
    fuel_a, fuel_b = FUEL_A, FUEL_B
    waste_a = waste_b = 0
    ref_a = ref_b = 0
    off_adv_b = 0
    switches_ok = True
    prev_off = False
    for k in range(n):
        off = bool((obits >> k) & 1)
        if off != prev_off and energy(a, b) != 0:
            switches_ok = False
        prev_off = off
        if (wbits >> k) & 1:
            if fuel_b <= 0:
                raise ValueError("request to an empty supply")
            cost = 0 if off else energy(a, b + 1) - energy(a, b)
            fuel_b -= 1
            if cost <= TOKEN_B:
                b += 1; waste_b += TOKEN_B - cost
                if off:
                    off_adv_b += 1
            else:
                ref_b += 1; waste_b += TOKEN_B
        else:
            if fuel_a <= 0:
                raise ValueError("request to an empty supply")
            cost = 0 if off else energy(a + 1, b) - energy(a, b)
            fuel_a -= 1
            if cost <= TOKEN_A:
                a += 1; waste_a += TOKEN_A - cost
            else:
                ref_a += 1; waste_a += TOKEN_A
    return dict(a=a, b=b, ref_a=ref_a, ref_b=ref_b, public=(a % TEETH_A, b % TEETH_B, fuel_a, fuel_b, waste_a, waste_b),
                interrupted=obits != 0, off_adv_b=off_adv_b, switches_at_zero_energy=switches_ok)
