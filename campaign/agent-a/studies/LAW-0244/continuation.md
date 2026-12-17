# A controlled continuation from 140 GeV through the QCD era

[First model](bridge-plan.md) · [Failure](bridge.log) · [Revision](anchored.md) · [Calculation](anchored.py) · [Results](anchored.log) · [Low-temperature bound](late/README.md) · [Lean](History.lean) · [Z3](checks.py)

The 140 GeV projection could miss later oscillations. A direct integration to nucleosynthesis would involve an enormous number of cycles. Use an energy estimate relative to a moving particular solution. The estimate is analytic conditional on derivative bounds. The thermal interpolation, checks of its coefficients and numerical evaluation are outside the proof kernel.

## Two histories

Reset N=0 at 140 GeV. Keep [the same variables](history.md) and s=s_i exp(−3N). First set F=F_i exp(−βN) with β=3.583857 matched to the inherited trace slope and evolve r_N=F−4r. This assigns a temperature T=C(4r−F)/(3s). At .4 GeV it gives gρ=27.91 and gs=26.70, missing the [reference](late/README.md) 57.09 and 55.36 by about half. Reject this as a quantitative thermal history. The file [bridge.py](bridge.py) records the initial exploratory diagnostic.

Next match both endpoints. Put f=F/r and fit a cubic in N/n where n=ln(s_i/s_f)/3. Match f and f_N at entry, f at exit and ∫f dN=ln(r_f/r_i)+4n. This fixes n=6.06653 and coefficients (.0205874,.0494025,−.234520,.286012). Conservation gives r exactly. Temperature decreases since F_N/r is between −.6 and 0, f<.13, and T_N/T=−1−(F_N/r)/(4−f). The unused 1 GeV reference is overpredicted by 1.27% in energy and 1.03% in entropy. Matching a few values cannot exclude narrow features in derivatives.

## Residual estimate

Use N subscripts and primes for mt derivatives. Take B=F+p with p=−r(F_NN+F_N)−F F_N/2, T_b=B_N, D=B_NN+B_N and b=(r+B²/4)/(1+B+T_b). For w=Y−B and z=V−hT_b the exact equations give

    w′=z,   z′=−(1+c)w−(3−d)hz−R,
    d=D/(1+Y+T_b),   c=T_b/2+d[(Y+B)/4−b],
    R=p+bD+B T_b/2.

This follows by subtracting the constraints for h² and b. With E=w²+z²+3hwz,

    E′+3hE=3h′wz−(2z+3hw)(cw−dhz+R).

Let S=√r_i <.0051, k the initial target normalization in [history](history.md), k/S<4.1×10⁻⁶. For the cubic, |F_N|≤.6r, |F_NN+F_N|≤2r, |p|≤2r², |p_N|≤17r², |p_NN+p_N|≤150r². The code bounds polynomial factors in the Bernstein basis on 16 subintervals using floating coefficients. Thus |B|≤.131r, |b−r|≤r², |D|≤2.01r. Expanding the defect as r(p_NN+p_N)+(b−r)D+(p F_N+B p_N)/2 gives |R|≤160r³.

On the bootstrap L=√(w²+z²)≤4k exp(−3N/2), r≥S² exp(−4N), so L/√r<.00055 for N≤7. The constraint gives .99√r≤h≤1.01√r (bracket using |Y|≤.001, |V|/√r≤.001, |Y|/√r≤.006). Therefore |d|≤11r, |c|≤3r, |h′|≤3r+L/2 and .99 L²≤E≤1.01 L². Write Q=exp(3N/2)√E/k. The energy identity and 2|wz|≤L² imply

    |Q_N| ≤ (10√r+L/√r) Q + 1.1 exp(3N/2)|R|/(k√r).

The norm inequality extends through zero almost everywhere. Since r≤S² exp(−3N), integrated coefficients are bounded by I=10S/1.5+8(k/S)(exp(3.5)−1) and J=1.1×160 S⁵/(6k). Hence Q₀ exp(−I)−J ≤ Q ≤ (Q₀+J)exp(I). For these entries Q₀<1.1, I<.035 and J<.005. This strictly improves the bootstrap and closes by continuity. At exit h<10⁻⁶. Convert to the [late invariant](late/README.md) using the triangle inequality for (p,hT_b) and factors 1±.00002 for the two modified norms. Add the late drift 4.5 exp(3n/2) r_f/k once. The computed late input lies on its small branch. The two calculations meet with common density, pressure and entropy at .4 GeV.

| Input at 170 GeV | Q at 140 GeV | Final amplitude bracket in target units |
|---|---:|---:|
| 5.4316 meV, zero | .99745 | .9573–1.0389 |
| 20 meV, zero | .01978 | .0190–.0206 |
| 20 meV, matched incoming | 1.00079 | .9901–1.0115 |

These are amplitudes. Square for abundances. The code also integrates the first .25 e-fold as a sign check. The 20 meV zero-input case cannot recover in this continuation. The near-unit brackets allow small shifts in the fitted mass or phase. They do not establish a precision relic prediction. Nonthermal transfer, new species, high-frequency structure, initial perturbations and a full nuclear reaction network remain outside this control.
