# What survives removal of the scalar walls?

[Protocol](plan.md) · [Additional test](extension.md) · [Profile](kernel.py) · [Variations](trial.py) · [Matching controls](matching.py) · [Lean](Free.lean) · [Z3](checks.py)

**The original tree admits an adverse trial at ℓ=2000 in the leading frozen-source form.** This is a conditional route to an upper bound on the first unstable degree. Determining a physical mode still requires a global reduction, a second sign and error control. Two auxiliary wave problems show how much matching alone can matter.

## Whole-domain variation

Keep [LAW-0238's shell, notation and Wick sign](../../LAW-0238/band.md), including its fixed compressible source profile, lapse inputs, three flat tensor propagators at leading order and whole-space decaying tensor response. Use the same [profile code](../../LAW-0238/fluid/kernel.py). The stellar radius is one. The hub radius is u=b_L x for visible radius x=.99+.01h. Its derivative with respect to h is .01ζ. Use the regular center and decaying exterior form domain. On h=.60 to .99 take a unit angular harmonic times

    χ_L=p(t)/u,   χ_R=0,   t=(u−u₀)/w,   p=t²(1−t)²,   w=u₁−u₀.

Extend by zero. Value and first derivative are continuous. This is an H² trial without any applied wall force. It need not be stationary, and the induced tensor fields extend beyond the support. In measure u²du the norm squared is w/630. Per unit norm squared the radial derivative cost is 12/w² by parts. The full first derivative cost is at most g=12/w²+ℓ(ℓ+1)/u₀²+σ². Applying the spatial Laplacian and using the triangle inequality gives squared norm at most k=(√504/w²+ℓ(ℓ+1)/u₀²)².

For each time, radial and angular coefficient D,G,A take the direct plus inverse-map terms from the profile, subtract the parent absolute exchange bound 3 max|Cᵢⱼ|² before changing leaf coordinates, and subtract 6p_tree/(1−2p_tree) times the corresponding squared maximum on the hub. Here p_tree=.0086543123993. This integrated bound follows by writing tensor sources as divergences, using trace reversal of norm one and counting six flux entries per derivative. It keeps the nonlocal response even where the trial vanishes. The lower estimate per unit norm squared is

    (630/w) ∫du [D σ² p² + G (p′/w−p/u)² + A ℓ(ℓ+1) p²/u²].

[Arb intervals](trial.log) enclose this estimate with h boxes. At σ=200, ℓ=2000 the lower ends for 128, 256, 512 boxes are 1.07794, 1.68481, 1.97800 times 10⁸. A negative lower end at ℓ=1500 cannot certify stability. An illustrative adverse correction bounded by 10g+10⁻⁶ k would still leave >25 million in the coarse calculation. A [second support](extension.md) avoids crossing the angular zero. On .68≤h≤.90 the lower coefficient A stays above 20 and at ℓ=5000, σ=500 the estimate exceeds 2.50×10⁹ before the same error allowance of less than 1.21×10⁹. There is no derivation of that error budget for finite gravity. Compact support still allows arbitrarily high Fourier tails.

If admissible after eliminating constraints, with errors controlled as above, this gives a positive top form value at σ=200. If the reduced physical symmetric pencil has a continuous finite top spectral value that is negative at some higher σ, a zero follows. If isolated from the essential spectrum there and the elimination is regular, it gives a growing mode and the lowest unstable ℓ is at most 2000. The confined proof used compact embedding and global bounds within the walls. Those steps do not carry to the open star without checking the interior, exterior, fluid, interface and constraint sectors. Neither an ultraviolet continuation nor positivity of a physical kinetic norm has been established. The lengths, rate units and lapse in these tests are supplied geometrically.

## Why a lowest degree cannot be read off the annulus

Take two different local wave controls. In the old .69 to .71 annulus set kinetic coefficient 175 and static energy ∫du [500u²χ′²−80ℓ(ℓ+1)χ²], consistent with the coarse L signs and magnitudes. Elsewhere use an ordinary unit-speed wave with *all* coefficients multiplied by Z. Match field and radial flux. The static extensions minimizing energy at given boundary values are the regular u^ℓ interior and the decaying u^(−ℓ−1) exterior. They cost Zℓu₋χ₋² and Z(ℓ+1)u₊χ₊² respectively. The monopole has no negative term. At fixed ℓ≥1 a negative direction gives a negative radial eigenvalue and exponential growth by the positive kinetic norm and the variational principle. Indeed only a bounded annular region can supply negative potential, the exterior has continuum threshold zero and the regular interior is compact in the radial norm.

Write y=ln(u/u₋), D=ln(u₊/u₋), ψ=√u χ. Dividing by 500 gives

    ∫₀ᴰ (ψ′²−q²ψ²)dy + L ψ(0)² + W ψ(D)²
    q²=.16ℓ(ℓ+1)−1/4,   L=1/2+Zℓ/500,   W=−1/2+Z(ℓ+1)/500.

For qD<π the endpoint-fixed minimum solves ψ″+q²ψ=0 by strict positivity on zero-endpoint differences. Its matrix has diagonal q cot(qD)+(L,W) and off-diagonal −q csc(qD). The energy divided by ℓ(ℓ+1) decreases with degree for each fixed χ after minimizing the interior and exterior. Thus adjacent positive and negative tests determine the first. [Arb](matching.log) verifies the determinant changes sign from 123 to **124** for Z=1 and 29631 to **29632** for Z=500 with positive first minors. Both use equal exterior wave speeds. The change is in impedance. These are controls for information lost by retaining only annular bounds. Neither implements the full three-metric tree.

Run `bash replay.sh` with the parent environment, or add `--skip-lean` for numerics and Z3. Lean checks the error reserve, conditional spectral crossing, angular monotonicity and matrix identities. Z3 checks the stated inequalities, zero and stable controls, and a possible reversal outside budget. The functional analysis, source identity and connection to the physical constraints remain separate from those algebraic checks.
