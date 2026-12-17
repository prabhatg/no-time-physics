# Can a fixed high-energy threshold fake a universal scalar?

[Plan](plan.md) · [Code](charges.py) · [Results](charges.log) · [Algebra](Match.lean) · [Proof log](Match.log) · [Sixth species](extension.md)

**Yes on one opposed-source ratio.** Give the rival a photon counterterm that cancels the titanium–platinum difference. The calcium isotope product ratio then stays below .99718 over the stated 20% coefficient family. Two free response coefficients can hide both differences. An exploratory six-species test removes the exact degeneracy in this model, although several slopes remain very difficult to measure.

## One-loop matching

Use s=βχ/M for a canonical scalar χ with β=1/√6. Slopes are derivatives of natural logarithms with respect to s at the vacuum. Hold the pole at 5 meV. Compare a fully metric theory in which all matter scales move together, with a theory fixing physical UV boundary data while the charged fermion masses move. A change of subtraction convention with parameters translated to the same observables cannot do this. At one loop, neglecting matching corrections and mass running, 2π/αₛ(μ)=bₙ ln(μ/Λₙ), bₙ=11−2n/3. Match the inverse coupling continuously at each heavy mass. With r the Λ₆ slope, t,b,c the three heavy mass slopes and gⱼ the Λⱼ slope,

    23g₅=21r+2t,   25g₄=23g₅+2b,   27g=25g₄+2c,   g=g₃.

Thus g=(21r+2(t+b+c))/27. This is the leading heavy-quark relation. See [scalar matching](https://arxiv.org/abs/0803.2360) and [radiative corrections](https://arxiv.org/abs/hep-ph/0312196). With mass slopes h=1 and r=1, g=1. With h=1 and r=0, g=2/9. Large higher-order and strange-quark effects can matter. Here the low energy light quark slopes are independently set to h in the baseline.

For a definite photon rival take a QCD × QED fermion model. Fix the abelian coupling at a physical UV scale of slope r. The IR inverse fine structure constant acquires (2/3π) Σ N q² ln(μUV/mᵢ). Give the three leptons weight 3, heavy quarks weight 3, and light hadronic thresholds a single effective scale Λ₃ with parton weight 2. Then

    E = d ln α/ds = (2α/3π)[6(h−r)+2(g−r)],    1/α=137.036.

This yields 0 for universal scaling and .00997952 for fixed UV. It is a diagnostic approximation. A full electroweak completion requires W and other thresholds and a hadronic vacuum polarization calculation. Allow an independent local photon operator to change E. It also requires independent choices of renormalized mass slopes to hold them fixed.

## Atomic charge and held-out test

Use [Damour and Donoghue, Eqs. 73–76](https://arxiv.org/pdf/1007.2792) for the response of a neutral atom. Write z=Z/A, n=1−2z, u=A^(−1/3), v=z(Z−1)u and F=A atomic mass units divided by measured atomic mass. Define the four charges

    H = F(.093−.036u−.020n²−.00014v)
    I = F(.0017n),     L = F(.00055z)
    D = F(−.00014+.00082z+.00077v)
    q = g + h₁ H + i I + l L + E D.

The first three slope differences h₁,i,l are the slopes of the average light quark mass, the d−u mass difference and the electron mass, each relative to Λ₃. The baseline uses h₁=i=l=k=1−g. For a purely metric coupling q=1 independent of the nuclear coefficients, consistent with the [total-stress result](../../LAW-0257/nuclear/README.md). Separate variations of the strange contribution, nuclear shell corrections and material chemistry are outside these approximations. Atomic inputs are the prior neutral Ti48, Pt195, W184 values and [NIST Ca](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Ca) 40 and 48, with ± one quoted uncertainty as a rectangular stress.

Use the prior ideal equal-thickness foil setup. A pole gives Yukawa strength qW qᵢ/3. The geometric product of two separately measured amplitudes cancels rigid gap shifts, yielding Rᵢⱼ=(qᵢ/qⱼ)². Require positive signed charges given a common sign convention. Sign-only ambiguities survive a magnitude measurement. Rw in the log is the W–W strength. One overall coupling rescaling by 1/qW can make W–W strength 1/3 for each adversary. This costs a free calibration. Product ratios remain unchanged. These rivals address ratio nulls, not equality of all absolute amplitudes.

| Rival | 48Ti/195Pt R | 40Ca/48Ca R | Yb E3/E2 log slope before rescaling |
|---|---:|---:|---:|
| Co-scaling |1|1|0|
| Fixed UV |.985088|.997914|−.06936|
| Photon tuned E=−1.07106 |1|.993879|7.444|
| Also i=−1.81747, E=−.813934 |1|1|5.657|
| i≈1204, l≈7446, E=0 |1|1|0|

The last line needs very large slopes, allowed only as a local algebraic counterexample. In this case the ideal leading optical energy scales with electron mass. At E=0 a photon recoil energy divided by its optical energy scales as mₑ/M_atom, so a 40Ca recoil ratio has slope ≈3186 after W calibration. This is a possible escape from optical blindness. Relativistic, reduced mass and finite-radius effects, the feasibility of such couplings and the transition structure of an actual apparatus would need checking. The flipped control reverses the fixed-UV differences while keeping g unchanged.

For the optical test use [Lange et al.](https://doi.org/10.1103/PhysRevLett.126.011102), leading Yb⁺ E3/E2 sensitivity −6.95 to ln α and measured ratio .932829404530965376(32), fractional error ≈3.4×10⁻¹⁷. In the ideal [52 μm slab setup](../../LAW-0257/nuclear/README.md), moving from the near to the far point one range away gives Δs≈7.286×10⁻³³ qW. The unrescaled fixed-UV clock change is −1.46×10⁻³⁴, roughly 2.3×10¹⁷ below that uncertainty. Its signed Ti–Pt acceleration contrast is −1.29×10⁻¹⁴ m/s². After rescaling, the clock change is the logged normalized slope times 7.286×10⁻³³. Clocks and foils need independent calibration. These estimates give no measured sensitivity to slab modulation.

## Why calcium works and when it fails

Let (P,Q) be Ti minus Pt differences of (H+I+L,D), and (R,S) the calcium pair in the same order. Setting E=−kP/Q leaves the calcium charge difference k(RQ−PS)/Q. Both k and RQ−PS are positive and Q negative at 20% stress. The tuned calcium **amplitude ratio** is

    1 + k(RQ−PS) / [(g+k(H+I+L)₄₈)Q−kPD₄₈].

Vary each of the nine printed coefficients independently by ±20%, **shared** across all nuclei. The numerator and denominator after combining terms are separately affine in each coefficient. The denominator and numerator stay negative at all 512 corners. Thus their ratio is a weighted mean of corner ratios with weights proportional to absolute denominators times the multilinear interpolation weights. Squaring gives R in [.98985,.99718] including the mass boxes. At 40% the upper endpoint approaches .999991. The .0001 gate loses its guarantee. These are chosen stresses, not confidence intervals. Isotope-specific corrections outside the box can change the inference. Ideally use product precision far below .0028 and limit uncorrected overall source spacing changes far below 110 nm at 39.47 μm.

## Rank and an extra material

If F=1 then I+2(.0017/.00055)L is constant across all atoms. The electron and isovector slopes cannot be separated by composition alone in that approximation. Measured F breaks the identity. With the four test charges differenced against W, the 4×4 charge determinant is near −4.79×10⁻¹⁹. After removing multiples of the F, Fz and Fv columns, it depends linearly on the surface and asymmetry coefficients times three common factors. A naive 20% interval gives an inconclusive sign. Factoring and checking vertices restores the negative sign. Reducing the surface coefficient and increasing the asymmetry coefficient by the same fraction near 21% makes the determinant vanish. Existence follows from the two opposite terms x,y and the exact crossing fraction (x+y)/(x−y).

[Exploratory extension](extension.md). Add [Al27](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Al), [Si28](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Si) or [Cu63](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Cu). Each yields an invertible 5×5 difference matrix with columns F,Fu,Fn²,Fv,Fz. Exact nulls force h₁=0 from Fu, E=0 from Fv, i=0 from F and l=0 from Fz, for every nonzero coefficient in the required positions. At ±40%, for five null signed ratios against W within 10⁻⁶, the Cu panel's interval inverse and row sums bound |(h₁,E,i,l)/qW| componentwise by (.110,.256,128,1845). The latter two are weak even at one ppm. Unknown nucleus-dependent corrections can exceed this algebraic rank signal. The procedure diagnoses identifiability inside the model, without establishing physical universality.

Run bash replay.sh or add --skip-lean. 17 Lean implications, 7 Z3 exclusions, 5 satisfiable controls, Arb at 128 and 192 bits. The continuum matching, atomic response model and detector integrals are analytical or supplied. No empirical likelihood. Absolute time, distance and ℏ are supplied. Ratios survive common unit changes and a fundamental metric with identical records is allowed.
