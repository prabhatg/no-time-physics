# Waiting does not enclose flux

[Design before sampling](plan.md) · [Synthetic generator](sample.py) · [Port counts](counts.log) · [Bounds](check.py) · [Results](check.log) · [Lean](Loop.lean) · [Axioms](Loop.log)

In [LAW-0253](../../LAW-0253/records/README.md) speed-dependent residence could mimic travel. Change the probe to a guided charged wave and add a second intervention sensitive to circulation. The records constrain **total duration and perimeter independently under calibration**. Two exact rivals survive.

## Local rule

For a single charge of magnitude e, minimal coupling adds the phase e∫A·dx/ℏ in a static field, using the calibrated orientation convention. Recombine a circulating branch against a reference held at the contact. The closed spatial integral is gauge invariant. A uniform normal field B gives eB times signed area divided by ℏ. A stationary portion contributes zero spatial current. It may still contribute dynamical phase, including through a magnetic moment. This difference between elapsed exposure and directed current is why a density or an energy ledger alone does not supply a trajectory.

Use a common dephaser acted on during both motion and storage. Let D be total branch time in T₀, L be perimeter in 2πR₀ and A be oriented area magnitude in πR₀². The base orientation has positive area by calibration. The field is b times the reference and h=±1 reverses circulation. Both controls, closure, launch, static track, phase reference, held branch, bath, endpoint markers and guide work are external resources. For each fixed arm and slowness s, require identical D and geometry over controls. The measurement model is

    V = C exp(−λD),       (X,Y) = V(cos φ,sin φ)
    φ = α(b) + δ(h) + μ b h A + ε(b,h).

Independent port trials conditional on clicks give signed ±1 with means X,Y. The law presupposes unchanged preparation and loss independent of the bit. Positive waiting contributes to D. It cannot increase perimeter for a given maximum speed. A speed-dependent intercept, arbitrary field-only or orientation-only delays in phase are allowed. The **joint** orientation and field phase after differencing must have residual magnitude ≤.01 rad at each magnitude, a physical calibration still needed. Magnetic deflection, guide deformation, reference drift, stored spin and coupler response can defeat this assumption.

## Inversion from records

Each row gives arm, slowness, orientation, field level, quadrature, positive port, negative port and blank counts. All 120 synthetic cells exceed 12 million clicks. There are 1.92 billion heralds and 115,195,580 blanks. Under the specified independent model the simultaneous probability of any normalized quadrature error above .002 is at most 240 exp(−24)<9.07×10⁻⁹ by Hoeffding and a union bound, conditional on click counts. This is a sampling guarantee under the generator law. There is no empirical likelihood.

Enclose the quadratures, form V and atan2, and intersect ln(C/V)/λ over settings. For b=1,2 sum h k φ(k b,h)/4 over h,k=±1. This equals μ b A up to the bounded joint residual and multiples of π/2. A signed phase alone can alias. The synthetic null averages each pair of opposite fields at fixed h and subtracts its zero-field phase. All such intervals include zero. This null assumes the generated affine field-only phase. It cannot detect a linear joint bias.

Use two inequalities for a planar closed track,

    √A ≤ L ≤ min_s 1.005 D(s)/s.

For the first, parametrize at constant speed over [0,2π] in R₀ units, center the path r, and write angle brackets for the parameter average. Then A=|⟨r×r'⟩|. Integral Cauchy and periodic Wirtinger give A²≤⟨|r|²⟩⟨|r'|²⟩≤L⁴. The latter inequality follows immediately by multiplying each nonconstant Fourier power by n²≥1. The second bound integrates the speed cap over moving time. Neither argument identifies the shape.

At b=1 intersect all wrap candidates with the kinematic area prior. At b=2 test the held-out angular combinations and refine the surviving intervals. Magnitudes of both the unwrapped trial target and the observed principal signed contrast are bounded by 4 radians in this run, so |n|>6 is impossible. Every stage retains exactly one branch after intersection. The duration inversion uses all measured visibilities, so this is a holdout of phase constraints only.

| Arm | D at s=1 | Area after first field | Area after second field | Perimeter |
|---|---|---|---|---|
| 0 | 1.0914–1.1487 | .9231–1.0791 | .9575–1.0421 | .9785–1.1444 |
| 1 | 1.5858–1.6540 | 2.1621–2.3380 | 2.1996–2.3016 | 1.4831–1.6503 |
| 2 | 2.5787–2.6623 | 6.1352–6.3644 | 6.1753–6.3260 | 2.4850–2.6662 |

Total duration ratio D₂/D₀ at s=1 lies in [2.2450,2.4393]. Perimeter ratio L₂/L₀ lies in [2.1715,2.7247]. All truth values are enclosed. For the last loop, an attempted L≤1.145 implies a direct signed phase deficit >.86 rad at b=1. The adjacent negative alias would require >.42 rad of compensation even for zero area. These margins refer to already widened constraints. The .01 allowance is assumed, not estimated from the same records.

## Attacks and experimental costs

- Equal unit circles with waits s(r+.12−1) reproduce every duration. Their signed flux fails. Release the joint-bias cap and add .18 b h (r²−1) locally during storage. This reproduces **every** port probability and blank count law, even the held-out slope and zero-field tests. A stationary replay on the actual storage elements with independent orientation commands and a blind magnetic switch would challenge such a coupler. A device that senses the replay can evade it.
- Even with perfect field calibration replace each circle by a stadium of cap radius .8r and straight side length 9πr/40, both in R₀. Area remains πr², perimeter becomes 1.025 times the original. Shorten waiting to s(.12−.025r), still positive for every arm. The same dephasing and flux records now describe different equilibrium spans. Applying the substitution to just one arm changes even the length ratio. A field gradient probing the second spatial moment could distinguish those particular shapes.
- At R₀=1 μm and u₀=100 km/s use T₀≈62.83 ps and field magnitudes 37.713 and 75.426 μT about the bias point. Required flux calibration is ±.56%, speed cap excess .5% and rate calibration ±.5%. The shortest nominal exposure needs visibility .975 exp(−.224)≈.779. [Ji et al., Nature 2003](https://pubmed.ncbi.nlm.nih.gov/12660779/) reported .62 in an electronic interferometer, about .159 less. This is a technology comparator from a different high-field geometry. It does not establish that all controls, losses and visibility can be achieved together. A single chiral edge alone cannot implement the required orientation flip.

Relative times come from records plus a common relaxation law. The length bounds additionally use a Euclidean plane, field-area conversion and calibrated maximum speed. Absolute scales remain supplied. Rescaling lengths by k, durations by a, fields by 1/k², rates by 1/a and speeds by k/a preserves the statistics. An identical-record fundamental metric is allowed.

Use bash replay.sh or bash replay.sh --skip-lean with the parent environment. Fourteen Lean statements verify finite algebra including the isoperimetric implication given the integral bounds. The initial rounded premise A≥6.17 was too weak for the desired Lean ratio proof. The recorded enclosure permits A≥6.175. Five Z3 exclusions and five witnesses concern the finite constraints, including one rationalized wrap example. Arb at 128 and 192 bits handles the angular and amplitude enclosures, conditional on the count error and calibration boxes. The sampling and periodic inequalities are analytical. No quantum dynamics of the real apparatus is certified.
