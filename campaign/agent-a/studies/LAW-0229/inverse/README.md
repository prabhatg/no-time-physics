# When a missing cross signal hides two nearby frequencies

[Protocol](plan.md) · [Arb and Z3](check.py) · [Results](check.log) · [Replay](replay.sh)

**Independent mathematical challenge.** At the [parent calibration](../../LAW-0228/transfer.md), the one-pole mixed reading at t=3 has magnitude 42.70271814. A degenerate orthogonal pair gives zero. Distinct, arbitrarily close poles can also give **exactly zero at that time**, with rank one separately at each mass. A much later beat reading exposes the split if a scale for the split and enough phase stability are available. These tests concern the projected linear model with two external sources. They do not impose universal coupling to a common stress tensor.

## Positive doublet preserving the paired data

Use the parent decimals P,H as exact inputs, f(s)=3/[(1+s)(1+4s)] and L(s)=(1+s)(1+4s)(1+16s). The atom has S=(P−H)/(16H−P), W=P/f(S). Replace it by

    x=S−d,   y=S+bd,   U=W b L(x)/[(1+b)L(S)],   V=W L(y)/[(1+b)L(S)].

For small positive d and b near one, U,V are positive. L(s)f(s) and L(s)f(4s) are affine, so these weights preserve **both** moments. In fact dν/L has fixed mass m=W/L(S) and mean S under any positive solution. Let Q(s)=(1+s)(1+4s), D(s)=1+64s. The third moment J integrates 3Q/D against this last measure. Subtract its tangent at S. The remainder is 3×3780(s−S)²/[D(s)D(S)²], strictly positive off S. Thus exact equality to the atom's third prediction forces a point mass. The doublet gives

    J_double − J_atom = 3 m ×3780 b d²/[D(x)D(y)D(S)].

This is a quadratic precision requirement at fixed P,H. The actual five-mass benchmark exceeds the atom by about .0866% and is not the exact-atom control. The close doublets below miss that third benchmark if exact equality is required. They pass its 1% band. Z3 checks the two affine identities, the cleared third remainder for the doublet and the two-vector Gram determinant identity.

For each mode, the two source couplings are √(weight/s) Q_E and ±√weight, with Q_E here the Euclidean momentum squared. At the pole the residue vector is proportional to (−√s,±1). Each outer product is positive semidefinite with rank one. Assign opposite relative signs to the two modes. Their sum has rank two since its determinant is UV(√x+√y)². The test therefore attacks identifying rank from finite-resolution data. Changing a field's overall sign would change both couplings and cannot generate the relative reversal.

## Exact cancellation in the parent pulse

For k=.5 write w(s)=√(s+.25), u=t−1, and

    F(w)=3π⁴ sin(w)/[w(w²−π²)(w²−4π²)],
    A(s)=√s F(w(s))/w(s).

F is the centered cosine transform of the drive sin⁴(πt/2) on [0,2]. Reuse the impulse convention of [LAW-0227](../../LAW-0227/response.md). After switch-off choose the mixed orientation

    M(t)=U A(x) sin(w(x)u) − V A(y) sin(w(y)u).

At d=0 the mixed reading at t=3 is 42.70271814… times (b−1)/(b+1). The derivative in b at one is nonzero. The implicit function theorem gives a smooth b(d) with b(0)=1 and M(3)=0 for all sufficiently small d. Arb brackets at least one such solution at each tested split by opposite signs and continuity. A root bracket suffices, with the whole bracket giving |M(3)| below 10⁻⁴⁵. The exact statement applies at a root.

For a diagonal contribution h(s), the same weights integrate h(s)L(s) against the fixed-mean measure. Taylor's theorem bounds the absolute error by m b d² sup|(h L)″|/2 over the split. For the massive gravitational exchange use the oscillator response Y with zero initial data and frequency w. After switch-off Y=F(w)sin(wu)/w. For the matter response use drive a plus the weighted sum of

    (a″+.25 a)/s − a + s Y

at fixed zero subtraction slope. At t=1 evaluate Y by decomposing the drive into cosines. Both diagonal errors at t=1,3 are below 1.66×10⁻⁶ relative in all four trials. The common massless term was removed, as were gravitational contact terms. Allowing a change of gravitational contact −∫dν/s also creates a correction of order d². The calculation compares with the single fitted atom. It does not match the five-mass pulse itself.

## Resolution, statistics and clocks

Let M be measured by an ideal detector with conditional sign mean μ=M/100, click probability η=.8 independent of sign and setting, and silence scored zero. This normalization keeps |μ|<1 since |F|≤.75 and U+V<120. Call the rival a null mixed channel, with otherwise matched diagonal records (it can be constructed by duplicating and orthogonalizing at each mass). Thermal counting is outside this calibration.

For 2≤t≤T, eliminate the second coefficient by M(3)=0. Using |sin(2w(y))|>.8 and the sine Lipschitz bound gives

    |M(t)| ≤ .75 W [T−1+2/.8] [w(y)−w(x)].
    |μ(t)| ≤ .27 d (T+1.5).

Here U≤W since L(x)≤L(S), and the frequency gap is at most 2.2d/(2√13). Against the null the one-shot relative entropy is at most ημ² by log(1+z)≤z. By the chain rule the same worst-case bound adds for n adaptively timed shots. Pinsker bounds the equal-prior error from below by

    max(0, 1−√(nη/2) × .27 d (T+1.5))/2.

This limit concerns the allowed delayed signs alone. At a fixed regular setting Fisher information for a parameter θ is η(∂θ μ)²/(1−μ²), with timing and gain calibrated. At t=3 this vanishes along the tuned family. A coherent joint measurement on the unknown modes is a different experiment.

If d is proposed independently, choose u as the closest integer multiple of 2π/w(S) to π/[w(S+d)−w(S−d)]. The frequency difference now accumulates approximately π while the nominal carrier cosine reaches 1. No fitted b enters this schedule. Arb tests the entire u±.05 interval, using each bracketed b. M is below −.9 times B=W A(S)=48.51056817… on each such interval. An offset of +.5 reverses the sign, so some intermediate offset erases the contrast. With the chosen orientation, a midpoint test on n independent attempts has both error probabilities ≤exp(−n(η .9 B/100)²/8) by Hoeffding. Demand each below .025, giving 242 launches. The guarantee is against a true null with controlled offsets and known orientation.

| d | Nominal t | Relative tolerance .05/u | Lower error bound at 10⁶ attempts by t=100 |
|---:|---:|---:|---:|
| .01 | 1156.96 | 4.33×10⁻⁵ | 0 |
| .0001 | 115605.47 | 4.33×10⁻⁷ | 0 |
| .000001 | 11560481.83 | 4.33×10⁻⁹ | .49133 |
| .00000001 | 1156048006 | 4.33×10⁻¹¹ | .49991 |

Zero lower bounds are inconclusive. The short test and the delayed test use very different coherence budgets. A search over unknown splits also needs multiple-test control. Visibility loss, unmonitored mixing or drift in the carrier frequency can defeat this design. Durations here are supplied via the drive and readout schedule, lengths via k and the reference mass. An order-clock implementation would need independently demonstrated accumulated phase precision. A fundamental metric producing the same records remains possible.
