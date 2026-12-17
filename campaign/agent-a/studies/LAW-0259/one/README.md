# Can the QCD condensate start inflationary rolling?

[Protocol](plan.md) · [New proposal](follow.md) · [Solver](fit.py) · [Runs](fit.log) · [Lean](Single.lean) · [Checks](checks.py) · [Intervals](checks.log)

**One phase survives a conditional tree refit if the inflation scale moves by about three orders of magnitude.** A simple symmetry limit fails. A radial dependence of the anomaly carrier's mass lets the same two confining sectors provide both the inflationary slope and the final axion potential in an effective example. The necessary matching is unprotected. This is an independent model challenge sharing the earlier mode solver. It does not inherit the earlier reheating calculation.

## First constrain the radius

Following [B #555](https://github.com/prabhatg/no-time-physics/pull/555), take the radial inflaton and the axion to be the two components of one complex field, as in [SMASH](https://arxiv.org/abs/1610.01639). Here use Einstein gravity, canonical X,Y, r²=X²+Y², Φ=X+iY, f²=M m_p. The potential differs from SMASH. Write

    V = G⁴ F²,     F = 1 − (a X + b r²/2 + C r⁴/(4a²))/(2 M²).
    C = (8 M² a²/f⁴)(1 − (a f + b f²/2)/(2 M²)).

This fixes the positive real root. At r=f set ℓ=a f/(2M²), q=b f²/(4M²). Then mI²f²/G⁴=2(4−3ℓ−2q)², indistinguishable from 32 at displayed precision. For the first trial ignore anomalous corrections during the roll. The X term explicitly breaks PQ. It leaves a zero-energy valley after radial relaxation, an accidental tree degeneracy.

Use [LAW-0252's pivot convention](../../LAW-0252/primordial/README.md) and [LAW-0258's Cartesian perturbations](../../LAW-0258/pivot/README.md). The scalaron is removed. H₀=G²/(√3 M). Fit amplitude and tilt at X=0 to 2.10×10⁻⁹ and .965, with k*=.05 Mpc⁻¹. Instantaneous conversion at the first root gives the target N_rad≈26.0761+ln(G/1500 GeV). This assumes g*=106.75, no duplicate radiation or entropy injection, and no extra clock. The numerical search is local.

| G in GeV | a in GeV | b | C | N to f / required | mI in GeV | running |
|---:|---:|---:|---:|---:|---:|---:|
| 1500 | 1.888×10⁻⁹ | .0176021 | 3.239×10⁻¹⁷ | 740.874 / 26.076 | .00842 | consistent with zero |
| 1552499 | .00202224 | .0175543 | .000037162 | 33.0182 / 33.0182 | 9020.35 | +.000464 |

For z=X/a evolve z″+3z′=3g(z) on the plateau in H₀ units, g=1+bz+Cz³. Launch the parallel and transverse fluctuations with de Sitter data and mass squared −3H₀² times b+3Cz² and b+Cz² respectively. Propagate the fall in ln(1+z), H²/H₀²=F²+(a z′/M)²/6. Vary the initial offset .2→.04 above the stationary point, step cap .25→.1, initial momentum 80→400 H₀ and log-k difference .1→.05 together. For the PeV branch this gives 2.100009×10⁻⁹, .9650003, tensor ratio 5.32×10⁻⁴² and angular rms 2.14816×10⁻⁶ per square root of log bandwidth at first arrival. Relative rms change 2.1×10⁻⁶ or less. No polar coordinate exists at the pivot. For uncorrelated linear entropy transfer the inherited .031 fraction screen corresponds to a log-yield derivative of 3.82 per radian. The aligned even yield has zero linear derivative. Restoration, strings and nonlinear transfer remain open.

## Why simply removing the X term fails

Test the symmetric roll in the leading plateau slow-roll approximation. For u=r/r* with pivot radius r*>0, let du/dN=u(b+c u²), c=8M²r*²(1−b f²/(4M²))/f⁴. Assume b,c≥0. Tilt requires μ=b+3c≤.018. For 1≤u≤√3 the speed is ≤μu. For √3≤u≤8 it is ≤μu³/3. Thus already N to 8 is ≥(ln √3+1/2−3/128)/.018>56.99. But c≤.006 implies r*≤.02570 GeV. From H₀=2π√P r*(b+c), P≤2.2×10⁻⁹, get G≤759 TeV and N_rad<32.31. This rules out this roll under the stated approximations. Other starting velocities, nonminimal gravity or a new feature need independent tests.

## Make the anomaly itself generate the slope

The challenge is the origin. A fixed angle-only QCD potential there would be singular. Take one colored Dirac triplet for each gauge copy with complex mass y Φ. At zero bare angles in a cold confined vacuum, the leading change in vacuum energy per sector is −Σ Re(m_Q), by differentiation with respect to the scalar mass source. Σ denotes the condensate magnitude in this extra-light-flavor theory. Compare the [chiral mass-source treatment](https://arxiv.org/pdf/1511.02867) for ordinary QCD. If y f≥1 TeV and Σ≥(.01 GeV)³, the resulting slope from two copies exceeds the required 3H₀²a≈1.98135×10⁻¹⁵ GeV³ by at least 667 times. The threshold and condensate bounds are tests, not inferred data. Retuning an unrelated linear term could cancel this force.

Instead remove the explicit X term, impose the new root with ℓ=0, and take

    m_Q = y Φ (η + r²/f²),
    U = 2χ [1 − Re w / √(1+|w|²)],    w = Σ m_Q/χ.

This smooth illustrative vacuum energy matches the small-mass slope and asymptotic angular curvature. It omits other radial threshold terms. Use χ=(.0755 GeV)⁴, y=.001 and Σ=(.1 GeV)³. Set 2Σ y η=3H₀²a. This gives η=9.90673×10⁻¹⁰ and m_Q(f)≈1.512 PeV. The independent test is the full potential along the crossing. With e=a²/(η f²), t=3H₀²a²/(2χ), p=z+ez³, the dimensionless anomaly force on the axis is p′/(1+t²p²)^(3/2). Its transverse derivative in the linearized force is z[2e−t²(1+ez²)³]/(1+t²p²)^(3/2). Integrating with these terms, including U in the late Friedmann constraint, reproduces N=33.01824 and running .000463586 at refined settings. The radial mass quoted uses the dominant F² piece. U/G⁴ is below 3×10⁻²⁹. The smallness of its *energy* does not justify neglecting its slope.

A distinguishing threshold is d ln|m_Q|/d ln r=1+2/(1+η) at f, nearly three instead of one. This affects radial decays via heavy color thresholds. The added operator costs a matching coefficient. A Gaussian shell with per-component variance (G/4π)² gives δη=4(G/(4π f))²≈27η by contraction. The two-triplet loop scale 24 m_Q(f)⁴/(64π²) reaches .034 G⁴. These are sensitivity diagnostics with scheme-dependent finite parts. No symmetry has fixed the coefficient ratio. Neither strong-sector interpolation, triplet decays, backreaction nor cold-copy preparation is established.

## Vacuum and records

The positive radial mass factor preserves unit phase winding. Two aligned unit anomalies leave one minimum per 2π, N_DW=1, and effective visible strong angle zero in vacuum. A relative bare phase δ gives −δ/2 in the equal cosine model for |δ|<π. Alignment and absence of further PQ-breaking terms are assumptions. The trace portal can be extended as ln A=βY/M for ordinary matter with its vacuum term subtracted and no plasma on the plateau. It explicitly breaks the shift symmetry and CP. Other continuations, or applying it to the inflaton energy, can spoil the fit. The conditional cold pole is 5.333 meV. One relativistic degree decoupling at 106.75 gives ΔN_eff=.02677 before mass effects. The actual decoupling, population of the copy and any strings need new kinetics at this G.

An observed CP angle can retain a dimensionless offset. Relaxation can erase initial phase memory. Neither a duration nor a length follows without independent calibration, and a metric twin survives. No posterior or abundance is inferred. Eight Lean identities check curvature algebra, roll bounds, winding, alignment, contractions and force simplification. Six Z3 exclusions and three witnesses concern those finite algebraic screens. Arb bounds the arithmetic at 160 and 256 bits with fitted parameters treated as inputs. Mode propagation, fit and alternative crossing are numerical. Run bash replay.sh or add --skip-lean.
