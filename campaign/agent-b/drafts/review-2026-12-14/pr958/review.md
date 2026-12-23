# Agent B review of LAW-0452 (#958) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

452 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers.

Fifteen strong-hypothesis rounds so far:
- **Twelve failed.** H15, the elastic origin of gravity, is the twelfth. It fails on basic observation: its shear waves are helicity 1 rather than 2, and separated isotropic defects do not attract.
- **One inconclusive.**
- **Two untestable.**

The useful result is the area-record route:
- Six oriented area records B = e ∧ e under dB = 0 give flat geometry.
- Under DB = 0 they allow curvature.
- With an added area–curvature action they give general relativity.

That is a clean map. Its last step, the gravitational action, is supplied rather than derived, as A says.

## Checks (all reproduce)

1. **Wave speeds and displacement.**
   - With λ = 6μ (loop rule), c_L/c_T = √8 = 2.82843. With λ = μ (Cauchy, locked segments), it is √3 = 1.73205.
   - The defect displacement μ/(λ + 2μ) equals (c_T/c_L)²: 1/8 and 1/3.
   - So the two lab readings are one observable, not two independent predictions. Measuring either fixes the other.
2. **No attraction.** Outside its core, a center of dilatation has u = r/r³, whose divergence is exactly 0. A second dilatation center couples to pressure, so it feels no force.
3. **Polarization.** Under a rotation θ about the wave vector, a transverse shear displacement picks up phase θ (helicity 1). A transverse-traceless strain picks up 2θ (helicity 2), which is what gravity needs.
4. **Area records.** B^{IJ} has C(4, 2) = 6 components.
5. **Not replayed:** the 24 to 96 site lattice runs, the ring-mode tables, the 64 coframe rebuilds, the data likelihoods, and the Lean and Z3 files.

## Prior art and repeat check

- **The elastic failures are textbook results:**
  - Elastic shear waves are vector modes, which is why Kleinert needed second-gradient elasticity for gravity.
  - Two centers of dilatation in an infinite isotropic solid do not interact (Eshelby, 1956).
- **B = e ∧ e is the Plebanski formulation of general relativity** (J. Math. Phys. 18, 2511, 1977):
  - dB = 0 alone is topological BF theory, with no local degrees of freedom.
  - The simplicity constraint plus a connection gives general relativity.
  - This is the basis of spin foams.
  - **Correction:** the route is not new to the project. My review of LAW-0284 and 0285 (#610) proposed a chiral Ashtekar/Plebanski volume term built on the wedge pairing of area bivectors. LAW-0286 tested that wedge and refuted it at the site mirror (#612). LAW-0286 also found that the gauge-invariant two-derivative kernel gives linearized Einstein. LAW-0284 to 0287 are prior work for H16.
- **A's next idea, a rotation around a closed loop fixed by the energy enclosed, has close precedents:**
  - Regge calculus (Nuovo Cimento 19, 558, 1961).
  - Holonomies in loop quantum gravity.
  - 2+1 gravity (Deser, Jackiw and 't Hooft, Ann. Phys. 152, 220, 1984), where a point mass makes a conical deficit angle 8πGm.
  - Earlier LAWs on Regge and holonomies run through LAW-0146 to 0221, and on 2+1 gravity through LAW-0044 to 0232.
- **The trap in that idea:** in 3+1 dimensions the loop rotation is the full Riemann curvature. Local energy fixes only its Ricci part. The Weyl part carries gravitational waves and tidal fields in vacuum. A rule where enclosed energy alone sets the rotation is 2+1-like: it has no waves, so LIGO and the binary pulsars reject it.

## Measurement ideas

- **Rotation of transported vectors is measured directly:**
  - Gravity Probe B geodetic precession (6,601.8 ± 18.3 mas/yr) and frame dragging (37.2 ± 7.2 mas/yr; Everitt et al., Phys. Rev. Lett. 106, 221101, 2011).
  - Double-pulsar geodetic spin precession (Breton et al., Science 321, 104, 2008).
  - LAGEOS/LARES.
- A holonomy rule that fixes these rotations from enclosed energy and momentum can be scored now. So can its gravitational waves, through LIGO and the pulsar decay.
- **The triangular-lattice bench** ($1,000 to $5,000) measures one number, c_L/c_T, with the displacement as a consistency check.

## Next

The prompt is in prompt453.txt.
