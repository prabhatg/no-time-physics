# Can a scalaron kick start the sextic curvature exit?

**Yes for an early displacement into the outer basin. The simple completion then faces a long-range force problem.** In 8 of 56 numerical launches the coupled fields enter an outer basin and lose the energy to return within 1.85 Jordan e-folds. None demonstrates a delayed end to a long inflationary plateau. A small launch can reverse the sign of the trigger mass while leaving the whole transition energetically forbidden. At the true minimum the gravity scalar mixes with the trigger. Raising the bare scalaron mass alone cannot shorten the long-range force enough in the tested hierarchy.

[Protocol](protocol.md) · [Numerical dynamics](dynamics.py) · [Trajectories](dynamics.log) · [Lean proofs](Sextic.lean) · [Axioms](Sextic.log) · [Z3 and Arb](checks.py) · [Certificates](checks.log)

## Independent two-field test

I used the potential and proposed threshold of [LAW-0248](../../LAW-0248/triggers/README.md) with the initial velocity of the gravity mode now free. The new derivation and integrator use the Einstein frame. No other sector exchanges energy in this test. The bath and the trigger are separate hypotheses in the parent study.

Write X=χ/v, z=X², r=v/M, B=1−3z/4 and W=(1−z)²(1+z). The Jordan Lagrangian density per proper volume is M²[BR+R²/(6m²)]/2−(∂χ)²/2−V₀ W. Set H²=V₀/(3M²), k=m²/(4H²). H denotes a reference false-vacuum rate, not the expansion rate after a kick. Introduce the full tensor coefficient Φ=B+R/(3m²), p=ln Φ and Einstein metric Φg_J. On its positive branch use τ=H t_E, l=p′, w=X′, J=r²/(6Φ). The Einstein kinetic metric in dimensionless coordinates is M² diag(3/2,r²/Φ). In units V₀,

    K = l²/4 + J w²,   U = [W+k(Φ−B)²]/Φ²,    E=K+U,    N_E′=h=√E,
    l′=−3hl−2Jw²−2U_p,    w′=(l−3h)w−U_X/(2J),    E′=−6hK.

The last identity is [Lean checked](Sextic.log). Jordan expansion N_J=N_E−(p−p₀)/2 is nondecreasing since h≥|l|/2. Both elapsed proper time and the wavelength of a gravity probe are metric inputs. A scalar section labels a transition but gives no independently calibrated duration or distance. A fundamental metric with the same record statistics survives.

## A barrier independent of scalaron phase

Completing a square gives

    [W+k(Φ−B)²](W+kB²)−kWΦ² = [W−kB(Φ−B)]².

Thus E≥kW/(W+kB²) for every Φ. Equality of the potential bound at B>0 occurs for Φ=B+W/(kB). Between z=0 and 1 maximize W/B². Its derivative has the sign of (1−z)(2−9z+3z²). The saddle at z_b=(9−√57)/6≈.2416943 has E_b=1.02164963 at k=25. The false stationary energy is 25/26. Scalaron kinetic energy above **.0601111693 V₀** is necessary to cross from the stationary coordinates, with Hubble damping increasing the required excess. At exactly X=w=0 the symmetry prevents any transition even at higher energy. A two-field seed matters.

For the entire homogeneous grid E_initial<17. Since W≥0, 25(Φ−B)²≤17Φ² forces B>0 and Φ<6B≤6. If z≤1.2, B≥.1, so Φ>.05. Otherwise W≥.088, again implying Φ>.05. This controls both coefficients throughout the evolution including after stopping the numerical solve. The positive field-space metric prevents a kinetic ghost in this truncation. It gives no control over higher operators or inhomogeneous fragmentation. The energy monotonicity and the barrier imply no return once the solution enters either side with E<E_b. The only stationary points within those sublevel components are the corresponding minima, since stationary Φ minimizes U there and the only interior extremum in z between wells is the saddle. These deductions use classical continuity, the stated equations and the sign branch. Lean and Z3 check the polynomial steps. Arb encloses the saddle and pole scales at 128 and 192 bits.

## Numerical test and controls

At m/H=10, take Φ₀=1.04, X₀=10⁻¹⁶, w₀=0 and l₀=±2√e. Set e to 0, .01, .1, .5, 1, 4 or 16 for r=1,.1,.01,.001. These are 56 rows including duplicated zero signs. A fixed Φ₀ changes R₀ at order X₀². DOP853 stops at τ=30 or a downward crossing of E_b−.0001. The log gives sampled extrema, not rigorous extrema between steps. R/R_i=k(Φ−B), R_i=12H².

| r | e | sign | Outcome | N_J at stop | Sampled minimum R/R_i |
|---:|---:|:---:|---|---:|---:|
| 1 | .01 | − | Trapped despite nominal mass flip below 2/3 | 29.419 | .582 |
| .01 | .1 | − | Trapped, transient | .2265 | −.281 |
| .01 | 16 | − | Outer | 1.6470 | −6.149 |
| .001 | .5 | − | Outer | .8620 | −.108 |
| .001 | 1 | + | Outer | 1.7651 | .043 |

All 48 other primary rows outside the eight outer cases stayed inside at sub-barrier energy. The four first outer rows were repeated with eightfold tighter tolerances and a √8 smaller step cap. Their final X differences were <10⁻⁶ and changes in N_J <3×10⁻⁸. The exact zero control stayed at zero. The nominal positive control X=.95 failed and returned to the inner basin. Holding Φ fixed far from its new minimizing value injected 11.90 V₀ in total energy. The successful seeded kicks provide the positive response. These runs establish numerical access, without a certified ODE enclosure, a prior over kicks or a quantum seed distribution. There is no model here to generate a late kick, protect the initial tiny seed or dissipate into radiation. Tunneling is outside the deterministic bound.

## Exploratory test of the true-vacuum force

The successful outer solutions raise a further problem. At X=1, Φ=1/4, the measured reduced Planck mass in Jordan units would be M/2. Use orthonormal Einstein perturbations in units of M, a=√(3/2)δp, b=δχ/(M√Φ). Then δΦ=√(2/3)a/4, δB=−.75b/r and W≈2b²/r². Expanding U gives the mass matrix in units H²,

    A = [[4k, √216 k/r], [√216 k/r, (192+54k)/r²]].

The opposite well reverses the off-diagonal sign. For the light eigenvalue x, let t=r². The eigenvalue identity t x²−(192+54k+4kt)x+768k=0 and 0<x≤4k give **11.69<x<128/9** for every k≥25 and 0<r≤1. The lower bound follows from determinant over trace. The upper follows from t x(x−4k)≤0. For minimal unscreened Jordan probes only the a direction couples at linear order. The eigenvector squared ratio b²/a²=216 k²t/(192+54k−xt)²≤216/2500, so its attractive strength α=(1/3)/(1+b²/a²)>.30. The Jordan pole is √Φ H√x, hence between 1.709 H and 1.886 H. The late force range is controlled by the vacuum scale even as the bare m increases.

* At H=.5 meV, the light range is 209–231 μm. The example r=.001, m=5 meV gives .88216 meV and α=.33333331.
* Calibrating M=2×2.435×10¹⁸ GeV to the final tensor strength with V₀=(1500 GeV)⁴ gives H=.266743 meV. For k≥25 the range becomes 392–433 μm. The dynamical kick grid itself uses only k=25.
* [Lee et al., Fig. 5, page 4](https://arxiv.org/pdf/2002.11761#page=4) place the 95% absolute limit graphically below .1 in both intervals. That is already a factor of three stronger than required for the light pole under the one-Yukawa comparison. The heavy pole adds an attractive, shorter-range component. A joint two-mass fit to torque data, screening or direct χ couplings require separate calculations. The plotted exclusion is an empirical comparison, not an interval certificate.

**Rival.** Replace the factor (1+z) in W by (1+z+2000z²). This leaves the false energy and quadratic mass unchanged. It replaces 192 by 192+96×2000 in the Hessian. At H=.5 meV, m=10 meV and r=1, [Arb](checks.log) gives a light pole of 4.931 meV and strength .333315. However at z=.5 the energy lower bound already exceeds 75 V₀ for k=100. The previous E<17 kicks could never reach the new minimum. Endpoint repair is not a working exit. A sharper deformation concentrated much closer to the true vacuum could be tested next.

## Replay

Run `bash replay.sh` with the parent pins, Lean 4.19.0 and MATHLIB_ROOT set to the built Mathlib checkout. Use `bash replay.sh --skip-lean` for the numerical and arithmetic replay alone. Both check the protocol hash, printed Z3 witnesses, both Arb precisions and the complete trajectory summary using four workers. The full replay checks nine Lean axiom reports. No observational likelihood is fitted.
