import math
import cmath
import numpy as np
from scattering import A, B, angle

def ring_reading(k, c, rival, obs, ray, log):
    from scattering import theta
    n = c['reserve']
    r = c['keep']
    seq = c['sequence']
    if obs:
        za = ray(A, [seq])[0]
        zb = ray(B, [seq])[0]
        splitter = np.array([[math.sqrt(r), -math.sqrt(1 - r)], [math.sqrt(1 - r), math.sqrt(r)]])
        live = 1.0
        out = []
        xs = []
        ys = []
        phasor = []
        sa = sb = 1 + 0j
        for step in range(1, n + 1):
            live, exitamp = splitter @ np.array([live, 0.0])
            sa *= za
            sb *= zb
            out.append(exitamp)
            xs.append(sa.imag)
            ys.append(sb.imag)
            phasor.append(sa)
        p = [a * a for a in out]
        log.update(issued_mass=1.0, returned_mass=sum(p), reserve_exhausted_mass=live * live, port_masses=p)
    else:
        va = sum((theta(A, x) for x in seq))
        vb = sum((theta(B, x) for x in seq))
        out = [math.sqrt((1 - r) * r ** i) for i in range(n)]
        p = [(1 - r) * r ** i for i in range(n)]
        xs = [math.sin(i * va) for i in range(1, n + 1)]
        ys = [math.sin(i * vb) for i in range(1, n + 1)]
        phasor = [cmath.exp(1j * i * va) for i in range(1, n + 1)]
    m = sum(p)
    mean = sum((i * q for i, q in enumerate(p, 1))) / m if m else 0.0
    ap = [(1 + x) / 2 for x in xs]
    bp = [(1 + y) / 2 for y in ys]
    if rival:
        v = sum((q * a for q, a in zip(p, ap))) * sum((q * b for q, b in zip(p, bp))) / m if m else 0.0
    else:
        v = sum((q * a * b for q, a, b in zip(p, ap, bp)))
    return (float(v), {})
