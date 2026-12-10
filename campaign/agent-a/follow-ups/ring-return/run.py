"""Issue 82: coherent two-tag transport with a separate ensemble position reader."""
import csv
import gzip
import io
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh

OUT = Path(__file__).resolve().parent
N, DELTA = 160, .004
K = 2 * np.pi * np.fft.fftfreq(N)
DIST = np.minimum(np.arange(N), N - np.arange(N))
HOME = DIST <= 3
AWAY = np.roll(HOME, N // 2)
Q0 = {3: .6, 6: 6 / np.sqrt(52)}
MOMENTUM = {3: .511684267, 6: .782150121}
PRED = {3: (1.021145, .912121, 1.838061), 6: (1.023132, .435813, 5.107786)}


def band(u):
    """Lowest two-particle eigenstate at each allowed ring momentum."""
    energies = np.empty(N)
    vectors = np.empty((N, N), complex)
    sites = np.arange(N)
    neighbor = (sites + 1) % N
    for i, k in enumerate(K):
        matrix = np.zeros((N, N), complex)
        matrix[sites, neighbor] = -(1 + np.exp(-1j * k))
        matrix[neighbor, sites] = matrix[sites, neighbor].conj()
        matrix[0, 0] = -u
        values, basis = eigh(matrix, subset_by_index=[0, 0], check_finite=False)
        energies[i] = values[0]
        v = basis[:, 0]
        vectors[i] = v * v[0].conj() / abs(v[0])
    return energies, vectors


def weights(center, width):
    offset = np.angle(np.exp(1j * (K - center)))
    a = np.exp(-offset**2 / (4 * width**2))
    return a / np.linalg.norm(a)


def packet(spectrum, weight, t):
    energy, vector = spectrum
    return np.fft.ifft((weight * np.exp(-1j * energy * t))[:, None] * vector,
                       axis=0, norm="ortho")


def local_energy(psi, u):
    # x = particle 1 site; r = particle 2 site minus particle 1 site.
    hops = (np.roll(psi, 1, axis=1) + np.roll(psi, -1, axis=1)
            + np.roll(psi, (1, -1), axis=(0, 1)) + np.roll(psi, (-1, 1), axis=(0, 1)))
    return float(-np.vdot(psi, hops).real - u * np.vdot(psi[:, 0], psi[:, 0]).real)


def marker(spectrum, weight, key, stream):
    home, away, norm_error = [], [], 0.0
    for t in range(521):
        psi = packet(spectrum, weight, t)
        p = np.sum(abs(psi)**2, axis=1)
        h, a = float(sum(p[HOME])), float(sum(p[AWAY]))
        home.append(h)
        away.append(a)
        norm_error = max(norm_error, abs(p.sum() - 1))
        stream.append([*key, t, h, a, 1-h, sum(p[np.roll(HOME, N//4)]), sum(p[np.roll(HOME, -N//4)])])
    armed = next((i for i, (h, a) in enumerate(zip(home, away)) if a >= .05 and h < .03), None)
    crest = None if armed is None else next((i for i in range(armed+1, 520)
        if home[i] >= .05 and home[i-1] < home[i] >= home[i+1]), None)
    return dict(armed=armed, crest=crest, initial_home=home[0],
                return_home=home[crest] if crest is not None else None, norm_error=float(norm_error))


def tags(spectra, weight, t, q0, key, stream):
    # Tensor product of uniform and contact tags. Retain all four branch amplitudes.
    branches = {}
    for c in (-1, 1):
        for b in (-1, 1):
            branches[c, b] = (packet(spectra[c], weight, t)[HOME]
                              * np.exp(1j * b * DELTA * q0 * t / 2) / 2)
    p = sum(np.vdot(a, a).real for a in branches.values())
    contact = 2 * sum(np.vdot(branches[-1, b], branches[1, b]) for b in (-1, 1)) / p
    uniform = 2 * sum(np.vdot(branches[c, -1], branches[c, 1]) for c in (-1, 1)) / p
    stream.append([*key, t, p, contact.real, contact.imag, uniform.real, uniform.imag])
    return np.array([contact, uniform])


def phase_ratio(spectra, weight, t, q0, key, stream):
    start = tags(spectra, weight, 0, q0, key, stream)
    end = tags(spectra, weight, t, q0, key, stream)
    phase = np.angle(end * start.conj())
    return dict(ratio=float(phase[0] / phase[1]), phase=phase.tolist(),
                visibility=float(min(np.min(abs(start)), np.min(abs(end)))))


def work_size(spectrum, weight, t, u, key, stream):
    psi = packet(spectrum, weight, t)
    psi[~HOME] = 0
    psi /= np.linalg.norm(psi)
    separation = np.sum(abs(psi)**2, axis=0)
    stream.extend([*key, int(i), int(d), p] for i, (d,p) in enumerate(zip(DIST, separation)))
    return (local_energy(psi, 0) - local_energy(psi, u),
            float(np.sqrt(separation @ DIST**2)))


def write_stream(name, records):
    f = io.StringIO(newline="")
    csv.writer(f, lineterminator="\n").writerows(records)
    (OUT / name).write_bytes(gzip.compress(f.getvalue().encode(), mtime=0))


def main():
    herald = [["u","width","direction","t","home","antipode","outside_home","quarter_plus","quarter_minus"]]
    local = [["u","width","direction","path","t","tag_home","contact_re","contact_im","uniform_re","uniform_im"]]
    spatial = [["u","width","direction","relative_index","shortest_separation","p_home_conditional"]]
    rows, rest_markers = [], []
    for u in (3, 6):
        spectra = {s: band(u+s*DELTA/2) for s in (-1, 0, 1)}
        for width in (.06, .09):
            rest = weights(0, width)
            control = marker(spectra[0], rest, (u, width, 0), herald)
            rest_markers.append(dict(u=u, width=width, **control))
            pair = []
            for direction in (1, -1):
                key = (u, width, direction)
                weight = weights(direction*MOMENTUM[u], width)
                mark = marker(spectra[0], weight, key, herald)
                t = mark["crest"]
                row = dict(u=u, width=width, direction=direction, marker=mark, passed=False)
                rows.append(row)
                if t is None:
                    continue
                lap = phase_ratio(spectra, weight, t, Q0[u], (*key, "lap"), local)
                still = phase_ratio(spectra, rest, t, Q0[u], (*key, "rest"), local)
                d = lap["ratio"] / still["ratio"]
                work, rms = work_size(spectra[0], weight, t, u, key, spatial)
                phase = lap["phase"] + still["phase"]
                expected, size, cost = PRED[u]
                ok = all([mark["initial_home"] > .20, abs(t-400) <= .18*400, abs(d-expected) < .003,
                          d > 1.01, min(phase) > 0, max(phase) < np.pi-.05,
                          min(lap["visibility"], still["visibility"]) > .97,
                          mark["norm_error"] < 1e-10, abs(work-cost) < .045, abs(rms-size) < .018])
                row.update(lap=lap, rest=still, D=d, work=work, rms=rms, passed=bool(ok))
                pair.append(row)
            if len(pair) == 2:
                error = abs(pair[0]["D"] - pair[1]["D"])
                for row in pair:
                    row.update(reversal_error=error, passed=row["passed"] and error < .001)
    passed = all(r["passed"] for r in rows) and all(r["crest"] is None and r["initial_home"] > .20
                                                    and r["norm_error"] < 1e-10 for r in rest_markers)
    write_stream("marker.csv.gz", herald)
    write_stream("tags.csv.gz", local)
    write_stream("separation.csv.gz", spatial)
    (OUT / "scores.json").write_text(json.dumps(dict(passed=passed, arms=rows, rest_markers=rest_markers),
                                                 indent=2, allow_nan=False) + "\n")
    if not passed:
        raise SystemExit("Frozen gate failed; all records retained.")


if __name__ == "__main__":
    main()
