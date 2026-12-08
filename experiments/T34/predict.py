"""Independent two-state closed form. Energy and time are in J and hbar/J."""
import argparse
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def save(path, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def coupling():
    cal = next(x for x in load(ROOT / "T28_calibration.csv") if x["material"] == "H")
    p = float(cal["rest_p_L"])
    return math.asin(math.sqrt(p)), p


def forecast(case, rule):
    b, mu, t = int(case["b"]), float(case["mu"]), float(case["time"])
    left = case["start"] == "L"
    g, _ = coupling()
    n0 = b if left else b - 1
    nl, nr = (b, b - 1) if rule == "dressed" else (n0, n0)
    a, d = (nl + .5)**2 / 2, (nr + .5)**2 / 2 + mu
    blocked = rule == "dressed" and nr < -2
    if blocked:
        zl, zr = 1 + 0j, 0j
    else:
        delta = (d - a) / 2
        freq = math.hypot(g, delta)
        co, si = math.cos(freq*t), math.sin(freq*t)/freq
        if left:
            zl, zr = co + 1j*delta*si, -1j*g*si
        else:
            zl, zr = -1j*g*si, co - 1j*delta*si
    pl, pr = abs(zl)**2, abs(zr)**2
    field = pl*(nl+.5)**2/2 + pr*(nr+.5)**2/2
    interaction = 0.0 if blocked else 2*g*(zl.conjugate()*zr).real
    defect = pl*(nl-b)**2 + pr*(nr-b+1)**2
    dressed_q = -2*(zr*zl.conjugate()).imag if rule == "dressed" else 0.
    return dict(case=case["case"], rule=rule, right=pr, flux=pl*(nl+.5)+pr*(nr+.5),
                field=field, matter=mu*pr, interaction=interaction,
                total=field+mu*pr+interaction, gauss_L2=defect, gauss_R2=defect,
                leakage=pl*int(nl!=b)+pr*int(nr!=b-1), dressed_Q=dressed_q)


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    values = [forecast(case, rule) for case in load(ROOT / "cases.csv") for rule in ("dressed", "bare")]
    save(out / "forecast.csv", values)
    g, p = coupling()
    save(out / "calibration.csv", [dict(material="H", right_probability=p, gate=1, g_over_J=g)])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=ROOT)
    main(p.parse_args().out)
