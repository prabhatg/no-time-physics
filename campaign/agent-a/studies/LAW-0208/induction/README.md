# Retuning masses cannot hide the required charged continuum

**Certified minimax result under a passive quadratic action.** Retain the [three-family charged continuum](../../LAW-0207/density/README.md). Even arbitrary positive mass mixing and additional passive channels cannot bring all five full spacelike exchange readings within 1% of the old benchmark. The sharp minimum worst error, or infimum with a fixed soft kinetic convention, is **1.32418333%**. The obstruction survives removal of the old mass floor. Changing the continuum itself can evade it.

[Primary plan](plan.md) · [Lean](Passive.lean) · [Exact algebra](guard.py) · [All triples](triples.csv) · [Sharpness](sharp.log) · [Altered spectrum](escape.log) · [Event density and finite detector](density/README.md) · [Replay](replay.sh)

## The subtraction that survives hidden modes

Write Q=k² and F for the full current-current exchange including any static local contact. Use R=16π²/F. The **target** inverse is

    R₀(Q)=Z₀/[1/(Q+1/4)+1/(16(Q+1))],   Z₀=316.018149876…

in the old charge convention. The **trial** microscopic charge is e²=4π/137.036, Z=16π²/e². For the primary test the same current sees the entire fixed contribution Y(Q)=Q z(Q) from the old diluted three-family optimum, with z(0)=P=16Z/17. [Frozen inputs](freeze.sha256) retain the original root and charge assignment. The ordinary tree at the old charge is a control with no compulsory cut.

Use a transverse field vector v, current direction ℓ and positive quadratic kernel K in units absorbing 16π². Assume the mandatory channel enters exactly as Y ℓℓᵀ. Other terms may be mass and kinetic matrices plus an integral of positive matrices against Q/(t+Q), t>0. This includes mixing and extra passive modes. Require the constrained quadratic minimum to exist, or use a finite infimum. Stable positive kinetic realizations have a positive spectral propagator up to a possible constant contact. Direct current contacts outside this action, independent higher derivatives, a running ℓ or screening of the mandatory channel itself are different assumptions.

**Analytical derivation.** Constrained minimization gives R(Q)=min_{ℓᵀv=1} vᵀK(Q)v by eliminating all unobserved modes. Thus **R−Y is concave**. For every fixed admissible v the remaining cost is a sum of affine and concave terms. Taking the infimum preserves their common concavity inequality. The [formal checks](lean.log) cover the cleared three-point implication and [exact algebra](guard.log) checks each kernel. The continuum and variational reductions are analytical.

## Sharp lower and upper certificates

For x<y<z interpolate the endpoints to y with left weight (z−y)/(z−x). Let M=R₀(y), C the chord of R₀ and G the gap of Y above its chord. Relative **exchange** error at most ε implies R between R₀/(1+ε) and R₀/(1−ε). Thus

    M/(1−ε) − C/(1+ε) ≥ G.

For the strongest triple (0,.25,16), M≈154.155195, C≈152.289165, G≈5.924954. The quadratic inequality requires ε≥.01324183329. A uniform attenuation of the forced cut would have to retain at most 83.22372% of it to pass this necessary 1% test. This is a necessary condition and does not guarantee success at other readings. The zero-cut control satisfies concavity. [All ten triples](triples.csv) use integer 4Q labels and lower ticks of 10⁻¹⁰. Fraction bounds exceeding one impose no restriction on an attenuation.

**Exploratory sharpness after the lower bound.** At the positive equality root, join R₀/(1+ε)−Y at 0 and 16 by the line c+dQ. It has c≈76.772475 and d≈291.489618. Adding Y back saturates three readings. The other two signed errors at 1 and 4 are −.65902% and +.36759%. This attains the bound with a free affine coefficient. With a fixed bright kinetic normalization, replace dQ by dQ/(1+Q/T). This is the stationary value per squared current field amplitude of d[Q u²+T(u−v)²], where v is the constrained current field. It uses a new positive mode, no additional bare kinetic term along v. As T increases it approaches the affine answer. [Arb](sharp.py) verifies worst error below .01324183331 at T=10¹⁴. The parent's rounded mass and multiplier with exact soft rescaling change Y by less than 10⁻⁸ on this panel. The sharp bracket uses the inherited root. These tests include the full contact. A radiative, contact-subtracted response is a different target.

## A changed spectrum can pass at another cost

**Certified constructive counterexample.** Let U=10⁻⁴. Keep only t≤U for every original and new row. Only the three equal-mass charged families contribute. Their charge sum is eight and they contain 21 compensated multiplets. With β=√(1−4m²/U) solve 32(atanh β−β)=P for m≈3.71014×10⁻²⁵. This leaves the same soft normalization but removes the bulk of the previous finite-wave current response. Let Yₗ denote this new Qz. For Q≥0,

    0 ≤ Yₗ ≤ ∫ J dt ≤ 16 U.

Write r=65/68, c=16Z₀/65, L=16Z₀/17 and b=576Z₀/18785. Exact division yields R₀=c+LQ+bQ/(r+Q). Use

    R_alt = c + Yₗ + LQ/(1+Q/T) + bQ/(r+Q),    T=10⁵.

Each rational term is a positive mass mixing of the preceding type. Only the coupled direction's kinetic term is induced. The two other kinetic terms are supplied. The charge magnitude is the trial e with total relative squared weight 17/16 after canonical soft normalization. This uses the full old target curve to design a rival. It is not a blind forecast.

The static strength is exact. On 0≤Q≤16 the inverse fractional error is bounded by 16U/c+16/T. Inverting gives an exchange error below **.0181%**. At high Q the residual constant in 1/R_alt is at most 1/(c+b+LT), so dropping it adds at most R₀(16)/(c+b+LT) to this panel's relative error. The slope ratio at zero is 6.26959. The **bare** line, formed by replacing Yₗ by PQ, has a pole at squared mass .0403311, below the original floor .25. The dressed line has continua below U and two isolated poles above support near .25000448 and .99999973. [The evaluator](escape.py) brackets zeros between singularities by monotonicity. Positive mixing implies positive residues. The changed support, extra mode and hidden light tree pole are substantial changes.

**Unpaid costs.** Spent stress is only .00035 out of B=8 log(2)/3, leaving 99.9811% independent. The proposed rate of the retained multiplets is at most 21U²/12. The [area prescription](../../LAW-0206/area/README.md) with h=1/U gives extra raw entropy per area 8.36×10⁻⁵, canceled by the scalar contact. The compensated equal masses preserve the free flat and Newton moments. Their unfiltered magnetic log is 83 with the old tower, not the target 75. Neutralizing 48 old complex scalars restores the unfiltered coefficient at the cost of changing the old charge assignment. A finite cutoff removes the asymptotic logarithm itself. If quantized as independent matter, each massive auxiliary field adds three polarizations and would require its own vacuum accounting, for example the prior [neutral companions](../../LAW-0206/vacuum/README.md). No joint interacting cancellation is established.

## Scope and replay

Run `bash replay.sh` with parent dependencies. The [density extension](density/README.md) answers reviewer #451 separately. All intervals assume the displayed free spectral reductions. The first dressed pole bisection exceeded the resolution of its mass bracket. Narrowing that bracket and stopping after 95 certified splits restored strict endpoint signs. No hardware observation is claimed. Metric length, evolution, mass and support scales are inputs. A fundamental metric remains allowed.
