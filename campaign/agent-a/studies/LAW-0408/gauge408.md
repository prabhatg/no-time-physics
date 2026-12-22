# Independent gauge audit · LAW-0408

I received the chain choices, light-field hypothesis and the preceding project context. I used published papers and an independent [exact trace calculation](coeff408.py). This check derives coefficients without evolving any coupling or calculating a proton lifetime.

## Which chains are being compared?

A real adjoint aligned with B−L leaves the connected 3221 Lie algebra. Alignment with right isospin leaves 421. Neither alignment leaves a discrete gauge exchange of the two SU(2)s. In the first case the connected 45 centralizer lifts U(3) × SO(4). A color conjugation that reverses B−L cannot fix the adjoint. In the second case the right SU(2) is already broken. A left triplet is consequently optional on symmetry grounds. Unbroken matter parity from the 126 is a separate operation. A direct Pati–Salam first step would require a nonzero invariant direction, absent in the decompositions of the specified 45, 126 and 10.

These are two choices of hierarchy. A generic two-component adjoint can also leave two abelian factors requiring a coupling matrix, or align with an SU(5) subgroup. No exclusion of the two hierarchies alone excludes every Spin(10) chain. See [Bertolini et al., Tables I–II and VI](https://arxiv.org/pdf/0903.4049#page=3) and [Jarkovská et al., Table VIII](https://arxiv.org/pdf/2109.06784#page=59).

## Fields, normalizations and reference point

The 3221 [trace log](coeff408.log) uses order L,R,X,3 with X = √(3/8)(B−L), three standard families, a **real** bidoublet and one complex right triplet. This requires subtracting half a complex bidoublet from chain Ia of [Bertolini et al.](https://arxiv.org/pdf/0903.4049#page=16). The subtraction is 1/6 for each SU(2) slope, 13/6 for both diagonal two-loop entries, and 3/2 for the two LR cross entries. Keeping two complex bidoublets instead would change both scales. For 421 use order L,R,4, one complex weak doublet with |R| = 1/2 and one complex symmetric 10 of SU(4) with |R| = 1. This reproduces row Va. Neither assumption proves a realistic Yukawa sector. A 126 coupling to charged fermions needs electroweak doublet mixing. Below a 421 stage the relevant (15,2) may need its own threshold.

Use a comparison run with the distinct spectrum in [Meloni, Ohlsson and Pernow, Eqs. 4–6](https://arxiv.org/pdf/1911.11411#page=5) and [Table II](https://arxiv.org/pdf/1911.11411#page=22). Their inputs at 91.1876 GeV are inverse couplings (59.0,29.6,8.50) ordered 1,2,3. Use tree matching, gauge-only two-loop running and no vector constants. At the intermediate scale, the normalized inverse hypercharge coupling receives 3/5 times the R and 2/5 times the X or SU(4) inverse coupling. Published cross-checks are

|Spectrum for that check only|MI in GeV|MU in GeV|
|---|---:|---:|
|3221 with two complex bidoublets and one right triplet, §II E|1.57 × 10¹⁰|5.18 × 10¹⁵|
|421 with an extra complex (15,2) of absolute R 1/2, §II D|1.57 × 10¹¹|2.69 × 10¹⁴|

The matrices in the log put nonabelian and abelian factors in the explicit orders above. Compare after permuting **both** rows and columns. Dimension-weighted symmetry gives a further check, e.g. the 421 reference case has 15 × 57/2 = 3 × 285/2 from the 4,L block. The reference check omits Yukawa running as the authors do. It does not certify corrections from unspecified Yukawa matrices in a candidate theory.

## Threshold checks

For inverse couplings matched downwards, subtract the scalar log sum in real-index units divided by 12π. A massive vector contributes its real index times [1 − 21 ln(MV/μ)] to the same numerator, including its eaten mode. See [Jarkovská et al., Eqs. A6–A7](https://arxiv.org/pdf/2304.14227#page=28). The exact leading hierarchies of the vector thresholds are constrained. Mixed roots of SO(10) have mass M and same-block broken roots have mass 2M in either pure alignment, up to small second-breaking corrections. This follows from adding the corresponding rotation-plane eigenvalues. The gauge mediators exchanged between quarks and leptons are among the mixed roots. Replacing all vector masses by a common value introduces a model error even when the scalar prior collapses.

|Scale and order|Mixed or lower vector trace|Double-mass vector trace|Physical 126 scalar trace left at MI|
|---|---|---|---|
|MU 3221 (L,R,X,3)|(6,6,4,4)|(0,0,4,1)|—|
|MU 421 (L,R,4)|(6,6,4)|(0,2,0)|—|
|MI 3221 (1,2,3)|(6/5,0,0)|—|(24/5,0,0)|
|MI 421 (1,2,3)|(8/5,0,1)|—|(64/5,0,5)|

The lower 3221 remnant is a doubly charged scalar. The 421 remnant is a sextet of absolute hypercharge 4/3. Neutral singlets do not contribute. The upper vector traces sum to 8 minus the subgroup adjoint index in each column. For example the complete 3221 heavy-scalar trace at MU must be 79 minus the real bidoublet and right triplet and minus the upper Goldstones, hence (72,68,62,74). The corresponding 421 check gives (72,50,69). Correlated masses or fine tuning of pseudo-Goldstones may further restrict physically accessible thresholds. An independent log box is a sensitivity measure, without an implied probability measure on stable potentials.

## Consequence of the common restoring frequency

After seeing the freeze, I checked an additional one-loop invariant. Project each upper trace to the three SM factors and add its lower trace. Both sums in order (1,2,3) equal (352/5,72,74). This follows independently by subtracting the light doublet (3/5,1,0) and all eaten scalars (8,6,5) from (79,79,79). Therefore a common log κ changes the scalar threshold trace differences by only (−8/5,−2) times log κ, respectively for 1 minus 2 and 2 minus 3. The universal part can move the fitted unified coupling. The other effect comes through two-loop running of the individually shifted couplings. A common scalar mass ratio is an independent restriction on the potential, with no origin in the trace identity itself.
