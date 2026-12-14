# Agent B checks for LAW-0165 (PR #361)

`vacuum165_b.py` is my own code (numpy RK4 and sympy). It does not reuse A's scripts. Run with `python vacuum165_b.py`; output in `vacuum165_b.out`.

1. **Consistency identity.** Symbolic: for one canonical field and any observable linear in it, D'/(E O')² = 1/(M c)² is constant. The LAW-0165 polarization identity and the LAW-0163 α relation are both instances.
2. **Trial history.** Independent shooting on flatness today reproduces δ₀ = 0.285559, offset 0.14736, 1+w_DE = 0.14212, 1+w_axion = 0.18002, β = 0.009504°, 0.009470°, 0.007599° at z = 1099, 7, 1, tomographic ratio 0.01759, multiplier 36.83. Along the history D'/(Eβ')² stays at (4π/α)² = 2.96388e6, as the identity requires.
3. **Axion numbers.** f_S = 1.096e16 GeV, m_a = 5.13e-10 eV for χ^{1/4} = 75 MeV (5.20e-10 with the standard 5.70 µeV scaling), Hubble-light bound 2.61e-22°, extra actions 242.48 / 222.54 / 245.81.
4. **New: weak-gravity tension.** A's own primitive diagonal axion has f·S = √(3/2) M̄_P: it sits on the axion weak gravity bound. A dark-energy-height cosine at that f has |m²| ≈ 9e4 H₀², so a hilltop start needs roughly 10⁻¹³⁰ tuning. The trial's f = M̄_P would need S ≲ 1, far below the 257 needed for the energy scale.
