# From the static response to a minimum loss into radiation

[Moving calculation](pair/README.md) · [Mass scan forecast](scan.md) · [Results](scan.log) · [Extended forecast](bound.md) · [Lean](Envelope.lean) · [Z3 and rational sums](envelope.py) · [Certificate](envelope.log)

## A bound beyond two mediators

**Analytical lower bound with certified finite constants.** Use the shallow pseudoscalar m=1.99 coupled locally to a unit mass Dirac particle and its antiparticle, with the free source normalization of the [decay calculation](pair/README.md). Let dν(t) be any positive spectral weight in squared vector mass t. Each vector couples to the same conserved current. At leading order assume independent free final modes and no additional decay amplitude. Require

    t ≥ 1/4,   W=∫dν ≤17/16,   D(0)=∫dν/t ≥ .99 × 65/16.

These conditions specify a minimum mass, a maximum total coupling and one static reading. There is no restriction on the number or placement of poles. For any of four supplied free residues at radial cutoff two, **Γ/(2−m) exceeds .01036967**. The proposed 1% width criterion fails. This is a limit on a model coefficient. It is fragile under changes to the source normalization and under higher orders.

For a pair of squared masses t,u, write n=m², λ=n²−2n(t+u)+(t−u)² and

    C(t,u) = ∫ dx dy / [1−(1−x−y)(tx+uy)−nxy]

over the unit triangle. With d the inverse projected residue, the leading width is

    Γ = [e²/(2π²)]² ∫∫ 1_open C(t,u)² λ^(3/2) dν(t)dν(u) / (64π m³ d).

The ordering of the pairs supplies the two permutations for distinct modes. Treating the same final state twice would invalidate this argument. Only the open region √t+√u<m contributes. Drop all channels with either t or u above 4/5. The remaining channels are open. Their denominator is positive, bounded below by 1−(4/5)v(1−v)−nv²/4 with v=x+y. Consequently C≥C(1/4,1/4).

Set b(t)=max(0,(4/t−5)/11) and J=∫b dν. Then J≥(4D(0)−5W)/11≥431/440. On the retained interval,

    0 ≤ b(t) ≤ (n−4t)/(n−1) ≤ 1,
    λ ≥ n[n−2(t+u)] ≥ n√[(n−4t)(n−4u)].

Thus λ^(3/2)≥[n(n−1)]^(3/2)b(t)b(u), since raising factors in [0,1] to 3/4 increases them. The positive double integral is bounded below by C(1/4,1/4)² [n(n−1)]^(3/2) J². [Lean](envelope-lean.log) checks the scaled floor and ordered-pair factorization for finite lists, Z3 checks the real inequalities. Nonnegative product integration extends the argument to positive measures. This extension presupposes that the width factors through the two independent spectral weights.

**Independent triangle certificate.** Expand 1/(1−z) with z=v(1−v)/4+nxy. In the term of order j choose h factors of v(1−v)/4 and k=j−h factors of nxy. Substitution x=vs,y=v(1−s) yields the positive integral

    binom(j,h) n^k 4^(−h) (j+k+1)! h! (k!)² / [(2j+2)!(2k+1)!].

Keep j≤500 and h≤5 only. Round each term down to 10⁻²⁰ before summation. This gives C≥1.17387740663019, consistent with 1.1739015591 by the independent quadratic antiderivative. Use e²>.499698, π<3.141593 and √[n(n−1)]>3.4237. For an additional conservative rounding use π<22/7 in phase space. The [inverse residue enclosures](pair/resolution.log) give the following lower bounds after conversion to percent.

| Radial nodes | Minimum width / rest gap |
|---|---:|
| 6 | 1.03696% |
| 10 | 1.04904% |
| 14 | 1.04799% |
| Continuous free derivative up to radius 2 | 1.04812% |

The smallest margin could disappear with roughly 3.7% more inverse residue or a 1.8% decrease in amplitude. No theorem about exact interacting widths, a changed radial cutoff, unstable mediators or coherent counterterms follows.

**Counterexample without the lower mass.** Take weights 81/2128 at t=.01 and the remainder of 17/16 at t=4. D(0) is exactly 65/16. Only the light pair is open. Bounding its integral by the .5-mass value gives width/gap below .00003101. A crude uniform denominator bound was insufficient and is preserved in the log. Measuring the low emission threshold rejects this rival. It does not reproduce the full spacelike curve.

## What a mass change would cost

**Exploratory, certified finite iterations.** [scan.py](scan.py) combines the separate pair and vacuum evaluators with the same e², both vector couplings, rest-only mass calibration, scalar and Dirac compensators at each vector mass, and a 10×26 radial and angular grid. D ratios are at Q=0. Rate ratios use a fixed transition at ω=1.5. The gravitational threshold solves p(k)=.05 for the lower of k,2k with a free slope and M_P²=B/(2π). Its kernel is strictly increasing for k>0 by positivity. We checked the spin integral against polarization at each bisection. This particular gravity calculation uses the unattenuated free spectrum. The old tower alone still gives .526011501 M_P.

| μ | Relative D | Relative rate | k*/M_P | Width / shallow gap | Shallow error P=6 | Held out P=8 |
|---:|---:|---:|---:|---:|---:|---:|
| .25 | 3.954 | 1.140 | .462684 | 1.472% | 2.008% | — |
| .5 | 1 | 1 | .496710 | 1.164% | 1.363% | — |
| 2/3 | .569 | .862 | .505116 | .828% | 1.089% | 1.192% |
| 3/4 | .453 | .782 | .507685 | .620% | .978% | 1.071% |
| 4/5 | .400 | .731 | .508906 | .484% | .918% | 1.006% |
| 7/8 | .337 | .650 | .510404 | .272% | .837% | .919% |

The last three masses meet the combined P=5,6 gap, residue, two-width and p(.25) gates at this resolution. Only 7/8 survives the new P=8 among the four held-out mass tests. None preserves the proposed static reading or the emission rate at 1%. At 4/5 the P=6 shallow errors for 6,10,14 radii are 1.005%, .918%, .881%. Resolution matters. The selection is conditional on a supplied line and does not determine a physical mass.

Allowing μ just below .5 in the original two-mode family gives a separate check. Z3 confines the allowed mass to [.497,.503] by D(0). On this box lower bound the open loop by taking .497 and the phase by taking .503 in both light and mixed contributions. This gives Γ/gap ≥.01154668 under the original 10-node normalization. The bound cannot be evaded by small mass tuning. All earlier control results remain in [the pair report](pair/README.md).
