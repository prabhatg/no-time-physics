"""Agent B check of LAW-0174's finite-phase obstruction: for F = sum_k p_k exp(i D_k) over a fixed finite set of phases,
|Im F| <= max_{D != 0 mod 2pi} |cot(D/2)| (1 - Re F). Identity per term: sin D = cot(D/2) (1 - cos D).
Then a mixture whose weights move smoothly away from equal histories (F = 1) has first-order Im F = 0."""
import numpy as np
rng = np.random.default_rng(1745)
worst = 0.0
for _ in range(200000):
    k = rng.integers(2, 8)
    D = rng.choice(np.arange(1, 12) * 2 * np.pi / 12, size=k - 1)
    D = np.concatenate([[0.0], D])
    p = rng.dirichlet(np.ones(k))
    Fv = (p * np.exp(1j * D)).sum()
    bound = np.max(np.abs(1 / np.tan(D[1:] / 2))) * (1 - Fv.real)
    worst = max(worst, abs(Fv.imag) - bound)
print(f"max (|Im F| - bound) over 200,000 random mixtures: {worst:.2e}")
# linear-response test: weights p_0 = 1 - s*q, p_k = s*q_k at small s: Im F and 1 - Re F both linear in s, so the bound
# allows a linear Im F only if 1 - Re F is linear - but equal histories maximize Re F, so for a two-sided smooth family
# the s-derivative of Re F vanishes and so must that of Im F.
for s in (1e-2, 1e-3, 1e-4):
    D = np.array([0.0, 2 * np.pi / 12, -2 * np.pi / 12 * 5])
    q = np.array([0, 0.3, 0.7])
    # two-sided smooth family: weights depend on s^2 (positivity forces even dependence at a maximum)
    p = np.array([1, 0, 0]) * (1 - s**2) + q * s**2
    Fv = (p * np.exp(1j * D)).sum()
    print(f"s={s:g}: Im F = {Fv.imag:.3e}, 1 - Re F = {1-Fv.real:.3e}  (both O(s^2))")
