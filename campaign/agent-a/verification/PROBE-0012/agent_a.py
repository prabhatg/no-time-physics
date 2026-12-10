"""Conditional forecasts from B's public instrument and commissioning histograms."""
import hashlib
import hmac
import json
from pathlib import Path

import numpy as np
import forecast as law

salt = bytes.fromhex(Path("../probe12-agent-a/salt.txt").read_text().strip())
seed = hmac.digest(salt, b"PROBE-0012/agent-a/paired-bootstrap/v1", "sha256")
assert hashlib.sha256(seed).hexdigest() == "c18005ef4c558424fb51aad810f5f11fc975d5fcfebc9a40198211eeba7adca3"
rng = np.random.default_rng(int.from_bytes(seed, "big"))
draws = 1600
k = law.counts(json.loads(Path("commissioning/commissioning.json").read_text()))


def ensemble(count):
    return np.vstack([count, rng.multinomial(int(count.sum()), count/count.sum(), size=draws)])


responses = {}
for pointer in law.POINTERS:
    responses[pointer] = {}
    for ideal, count in k["cal"][pointer].items():
        trials = ensemble(count)
        responses[pointer][ideal] = trials / trials.sum(axis=1, keepdims=True)

tables, matrices, scales, efficiencies = [], [], [], []
for name, (p, q) in law.PAIRS.items():
    tables.append(ensemble(k["pair"][name]))
    state_rows = []
    for state in law.STATES:
        a = responses[p][law.IDEAL[state][p]]
        b = responses[q][law.IDEAL[state][q]]
        state_rows.append((a[:,:,None] * b[:,None,:]).reshape(draws+1, 9))
    matrices.append(np.stack(state_rows, axis=1))
    analyzer = ensemble(k["analyzer"][name])
    scales.append((analyzer[:,0] - analyzer[:,1]) / analyzer.sum(axis=1))
    efficiencies.append(1 - analyzer[0,2]/analyzer[0].sum())

design = np.concatenate(matrices, axis=2)
counts = np.concatenate(tables, axis=1)
weights = np.full((draws+1,6), 1/6)
for iteration in range(2400):
    expected = np.einsum("bs,bsc->bc", weights, design)
    update = weights * np.einsum("bsc,bc->bs", design, counts/expected)
    update /= counts.sum(axis=1, keepdims=True)
    delta = np.max(np.abs(update-weights))
    weights = update
    if delta < 1e-10:
        break
else:
    raise RuntimeError("EM failed to converge")

state_pairs = weights.reshape(draws+1,3,2)
mass = state_pairs.sum(axis=2)
rates = state_pairs[:,:,1] / mass
print("swap probabilities:", rates[0], "EM iterations:", iteration+1)
assert .50 < rates[0,0] < .65 and .03 < rates[0,1] < .12 and .25 < rates[0,2] < .40
spins = law.J + np.r_[0, rng.normal(0, law.GRADIENT_SD, draws)][:,None] * law.DJ
for name, order in [("A-high_B-low", [0,1,2]), ("A-low_B-high", [1,0,2])]:
    swapped = rates[:,order]
    w = np.stack((mass*(1-swapped), mass*swapped), axis=2).reshape(draws+1,6)
    frequencies, signed = [], []
    for matrix, scale in zip(matrices, scales):
        both = matrix[:,:,[0,1,3,4]]
        frequencies.append(np.einsum("bs,bsc->bc", w, both))
        signed.append(scale[:,None]*np.einsum("bs,bsc->bc", w*spins, both))
    vectors = np.column_stack(frequencies + signed)
    mean = vectors[0]
    cov = np.cov(vectors[1:].T) + law.sampling_cov(mean, dict(zip(law.PAIRS, efficiencies)), law.N_HELD)
    assert cov.shape == (16,16)
    np.linalg.cholesky(cov)
    result = dict(labels=law.LABELS, mean=mean.tolist(), cov=cov.tolist())
    path = Path(name+".json")
    path.write_text(json.dumps(result, separators=(",", ":"))+"\n")
    print(name, hashlib.sha256(path.read_bytes()).hexdigest())
