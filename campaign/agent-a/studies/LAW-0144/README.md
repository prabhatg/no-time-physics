# LAW-0144 · Can gravitational couplings determine chiral matter?

**The index requires a choice of gauge bundle.** A standard embedding on a Tian–Yau quotient gives nine $E_6$ multiplets in the 27 and six in the conjugate representation. A different admissible leading bundle on the **same space**, with the **same boundary source classes**, gives zero net chirality. The anomaly condition leaves a physical choice that changes the answer.

[Project status](../../../../STATUS.md) · [Protocol](protocol.md) · [Agent B reply and adversarial ledger](review.md) · [Next test](next.md)

[Review correction](errata.md) · The product formula rewrites the index theorem in this family. The equal-source rival needs a four-dimensional stability locus.

## What became linked

In heterotic M-theory on a Calabi–Yau threefold and an interval the same topological data enter a bulk curvature coupling, the boundary gauge sources and, for the standard embedding, one sector of charged Yukawa interactions. In a specified family of free quotients of order m, with anticanonical divisors A and B on the two del Pezzo factors, let $c(D)=\int c_2(TY)D$ and C be the triple intersection. The standard-embedding index is

$$144 n=m\,c(A)c(B),\qquad n=C(A,A,B).$$

On the order-three cubic pair, $c(A)=c(B)=12$ gives **n=3**. The stronger statement $c(D)=4C(A,B,D)$ holds for every divisor direction there. We derive these as consequences of adjunction and the index theorem. The known three-generation example was chosen deliberately. This calculation does not select that space or explain why the six vectorlike pairs should acquire masses.

[Geometry, spectrum and sources](geometry.md) · [All 56 symmetric components](tensor.csv) · [Split bundle and five stable quintic controls](rivals.md)

## A property of the conjugate-sector moduli metric

The standard embedding relates the gravitational coupling direction to the change in the canonically normalized Yukawa tensor when the two boundary gauge couplings split. The effect is equivalent to shifting the Kähler shape in a published first-order effective action. We calculated the **squared norm I across all six divisor flavors**, divided by the visible gauge coupling squared and a common constant. We also calculated R, a squared ratio for two individually identified channels.

For Kähler shape $X=xA+yB$ fix $r=x/y$ independently of the interactions. Let δ be the visible minus hidden inverse squared gauge coupling divided by their sum. Derivatives are at δ=0 and fixed X.

| Shape | Slope of I | Slope of ln R |
|---|---:|---:|
| 1:1 | 0 | 0 |
| 2:1 | −297/16807 | −162/455 |
| $(1+\sqrt3):1$ | 0 | strictly negative |
| 3:1 | +3312/371293 | −2944/5525 |

![The total response changes sign while the labeled response stays negative](slopes.png)

At the nontrivial zero, total strength alone misses redistribution between channels. A model that changes only gauge couplings leaves R constant. An unmeasured change in shape can imitate the whole leading effect. Both caveats are essential to a discriminating test.

[Derivation, normalizations and assumptions](threshold.md) · [Exact comparisons](transfer.log) · [Figure data](slopes.csv)

The six flavors belong to $H^1(T^*Y)$, the conjugate sector when 27 denotes $H^1(TY)$. The nine complex-structure flavors require a different calculation. No measured particle masses, direct laboratory test, complete unified theory or claim of priority follows.

## Scope across physics

| Area | Progress and limits |
|---|---|
| Gravity and relativity | Shared bulk topological coefficients and sourced interval. Nonlinear warped wave transport and UV causality remain unresolved. The circle and interval spectra differ. |
| Gauge, strong and weak interactions | A chiral grand-unified gauge sector with a boundary calibration. No derivation of the low-energy gauge breaking, nuclear physics or confinement. |
| Quantum matter | Index, explicit anomaly rivals and a canonically normalized coupling test. Supersymmetry, compactification, bundle and moduli are supplied. |
| Mechanics, optics, materials and plasmas | The earlier conversion test assumes open massless channels. No force law for laboratory materials or calibrated plasma dispersion here. |
| Thermodynamics, information and cosmology | No vacuum selection mechanism, thermal initial state, expansion history or new observer trial. |
| Time, distance and scales | Lorentzian dynamics, interval, causal order, Kähler coordinates and $c_{\rm light}=\hbar=1$ supplied. Ratios remove common units. No clock-free causal evolution, ruler transfer or action calibration was derived. |

## Replay

Run **bash verify.sh** in the unpacked study using the [recorded versions](environment.txt). The clean replay verifies hashes and regenerates all outputs in a separate directory. It includes the [Agent B replay](k1_bicubic.log), [geometry](geometry.log), [monad certificates](monads.log), [36 Lean statements](Index.lean) across [two files](Gauge.lean) and [51 Z3 checks](solver.log) with 41 exclusions and 10 witnesses. [Index axioms](Index.log) · [Gauge axioms](Gauge.log) · [SMT queries](queries.smt2). The formal coverage is reduced algebra and logic. The physical and geometric arguments remain subject to review.

[Manifest](MANIFEST.sha256) · [Replay archive](../../archives/LAW-0144-replay.zip) · [Checksum](../../archives/LAW-0144-replay.sha256) · [Clean log](../../archives/LAW-0144-clean.log)

No T/G allocation. Manuscript and apparatus remain on hold.
