# Magnetic moments distinguish a stadium but leave perimeter ambiguous

[Design](plan.md) · [Synthetic source](sample.py) · [Port counts](counts.log) · [Inference](check.py) · [Results](check.log) · [Algebra](Moment.lean) · [Lean log](Moment.log)

The [previous stadium](../../LAW-0254/records/README.md) matched circulation, duration and blank rates despite having a 2.5% longer perimeter. A radial field gradient distinguishes it. A new pair of rivals proves that even exact measurements of **all polynomial magnetic profiles up to any fixed finite degree** can leave more than 4.33% ambiguity in perimeter in the ideal path model. Both conclusions require explicit physical assumptions.

## Intervention and controls

Use the parent single-charge loop against a reference at the contact. Units are R₀=1 μm for coordinates, 2πR₀ for perimeter L, 100 km/s for speed and T₀=62.83 ps for duration. For a simple positively oriented planar interior E write

    A = ∫_E d²x/π,     M = 2∫_E r² d²x/π.

The holonomy e∮A_vector·dx/ℏ probes A in a uniform normal field and M in a field proportional to 2r². A local static source-free extension of the second profile is (4xz,4yz,2x²+2y²−4z²) in dimensionless coordinates. Its divergence and curl vanish. This specifies the local field derivatives, leaving coil design and boundaries open.

For each profile and amplitude use signs h for orientation and b for field. The signed contrast Σbhφ(b,h)/4 removes field-only and orientation-only terms. Run a separately sampled zero-area storage monitor with the same commands. Subtract its signed contrast to remove unknown joint background, requiring the mismatch of joint phases to stay within .0005 rad. This is a strong hardware calibration assumption. The monitor itself should see a nonzero joint bias. Winding, motion outside r≤1.5, differential magnetic deflection, guide response, reference spin rotation and differential loss can all defeat the idealization.

The [port table](counts.log) gives profile, amplitude, field sign, orientation, circulation flag, quadrature and counts (positive, negative, blank). There are 10.24 billion simulated heralds and 614,381,446 blanks. At 128 million or more accepted trials in each cell, simultaneous normalized quadrature errors ≤.00065 have failure probability ≤128 exp(−128000000 × .00065²/2)<2.32×10⁻¹⁰ by conditional Hoeffding. This assumes independent trials and unbiased losses. A shared clock phase, readout basis, field profile, heralds and closure are external resources. No empirical likelihood.

## Results

Arb at 128 and 192 bits encloses each principal atan2 and visibility from the two quadratures. The monitor differs from zero modulo π/2 by more than .035 rad at every setting. Invert the difference of signed contrasts modulo π/2, correcting for up to .1% amplitude uncertainty and .0005 rad mismatch. The support implies A≤1.5² and M≤1.5⁴. Thus the maximum weak response is below .761 rad. Enumerate wraps −4 through 4 for each amplitude, sufficient since the principal observed difference has magnitude <1 and the product with the prior has magnitude <4. Require consistency at full amplitude with the weak inversion. Each step leaves one branch.

| Quantity | Weak constraint | After full field |
|---|---:|---:|
| Area A | .98292–1.01846 | .99449–1.00530 |
| Radial moment M | .98162–1.01712 | .99459–1.00540 |

Using V=C exp(−λD), C∈[.973,.977] and λ∈[.199,.201], the storage monitor reads D∈[1.09982,1.14058] and circulation with storage reads [1.09983,1.14014]. Hence the speed cap gives L<1.14584, including arbitrary nonnegative stationary waits.

The ratio M/A² is below 1.01663. For a centered stadium of radius a=.8 and straight side d=9π/40, integrating the rectangle and translated semicircles gives

    A = a²+2ad/π = 1,
    M = a⁴ + a d³/(3π) + a²d²/2 + 4d a³/π = 1.0602665…

Translation by x adds 2A|x|² to M. Rotation and uniform dilation preserve the centered ratio. The full field splits the unit-area case by .03616 rad. An active memory that detects circulation and injects the negative of this difference only on that branch passes all controls, violating the mismatch cap.

## What the moments prove

Let B be the centered disk with normalized area A. Both E outside B and the missing part of B have normalized area H. The extra material minimizes its radial moment in the adjacent outer annulus. Missing material maximizes its radial moment in the adjacent inner annulus. To prove either claim, exchange equal area across the circular threshold, using monotonicity of r². Therefore

    M−A² ≥ [(A+H)²−A²] − [A²−(A−H)²] = 2H².

Exact equality M=A² identifies the disk up to a null set, hence the circular boundary for regular simple domains. For these records 2H/A<.183. This bounds symmetric difference, with no converse perimeter stability.

## Exact finite-profile obstruction

For any finite polynomial degree d, choose integer n>d and n≥4. Set ε=.24/n. Compare two smooth star-shaped guides

    R_k(θ)²=1+ε cos(kθ),      k=n or 4n.

They are simple, have area one and M=1+ε²/2. For a monomial of degree j≤d the polar integral has angular factor cos(θ)^a sin(θ)^(j−a) times R_k^(j+2)/(j+2). The first factor has Fourier support |l|≤j. The radial factor is invariant under 2π/k translation, so every nonconstant such harmonic integrates to zero by summing over shifts. Its mean is independent of k by substitution. Hence all these fluxes coincide exactly, regardless of amplitude. Neither shape need be a disk.

Write L_k=⟨√(R_k²+R_k'²)⟩ where angle brackets denote angular mean. Put t=kε. Cauchy gives L_k≤√(1+t²/[8(1−ε)]). For a lower bound, expand √(1+x)=1+x/2−x²/[2(1+√(1+x))²] at x=ε cos(kθ). The extra speed above R_k equals R_k'² divided by the sum of the speed and R_k. Bounding that sum from above yields

    L_k ≥ 1 − ε²/[4(1+√(1−ε))²]
          + t²/[16(1+ε)√(1+ε+t²/[4(1−ε)])].

With ε≤.06 the bounds give L_n<1.003823, 1.047333<L_4n<1.05951 and L_4n/L_n>1.0433. At unit speed choose waits 1.12−L_k. Both remain positive. The spectra of these ideal flux measurements, durations, monitor readings and loss laws coincide. For the actual two-profile disk protocol take n=8. Both rivals can also match the disk **exactly** through a joint residual of at most .00027 rad opposing the small moment excess. This is inside the assumed mismatch cap. Even with zero residual the two rivals match each other. Increasing n approaches the disk moments with no vanishing perimeter gap. A lower bound on bend radius or finite guide resolution could constrain n and must be charged as extra input.

## Feasibility and scope

The uniform and radial field coefficients are ±31.43 and ±125.71 μT. At unit radius the full radial gradient is about 503 T/m. A .5 mrad differential systematic allowance and .1% field control remain unverified. Required nominal visibility ≈.779 exceeds the .62 in [Ji et al.](https://pubmed.ncbi.nlm.nih.gov/12660779/) by .159 in absolute units, a comparison with different apparatus. State preparation, pulse matching, shot throughput, reversal and dephasing calibration costs are unresolved. The ideal centerline model assumes all other phases are canceled or matched. High spatial harmonics may cause uncompensated dynamical phases or scattering in a real guide.

Total exposure is inferred from records given a calibrated common relaxation law. Spatial moments and the speed cap require a background plane, a guide, a magnetic scale and matter coupling. Charge holonomy supplies an integral of directed transport. Oscillation counts or total dwell do not recover the missing shape. A fundamental metric reproducing all records remains possible.

Run bash replay.sh or bash replay.sh --skip-lean with the enclosing environment. Sixteen Lean lemmas check scalar implications, including the shell deficit, harmonic cancellation step and perimeter comparison. The integral and Fourier arguments are analytical. Z3 checks six exclusions and four witnesses on rounded constraints. Arb certifies finite numerical bounds conditional on the input calibration and sampling event. No physical trajectory or hardware likelihood has been certified.
