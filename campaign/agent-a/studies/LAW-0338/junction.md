# A local matter experiment on eight order settings

The question from [LAW-0337](../LAW-0337/matter.md) is whether a local preparation fixes how matter weights geometry. Compare the response from an equilibrium field and a [direct use of the gravitational kernel](order.md). Both consume the same order. Their answers disagree.

## Mechanism and observable

Intersect two total rankings. A common minimum and maximum enclose three chains whose order across arms is reversed between rankings, so the arms are mutually incomparable. A local bit on each arm reverses two adjacent internal events in just the second ranking. This turns three links in series into two parallel paths of two links. There are L additional cover links at each end of each block, hence $6L+8$ events in every setting. [Construction](junction.py) extracts covers directly from empty intervals. Labels and arm access are supplied. Different realizers of the same marked order receive no extra multiplicity.

On this cover graph use the positive quadratic energy

$$
x^*Kx=\sum_{ij\text{ cover}}|x_i-U_{ij}x_j|^2+s|x_{\min}|^2+m^2\sum_i|x_i|^2 .
$$

Unit stiffness, a flat complex site measure, $s>0$, parallel transport equal on both routes through a diamond, and counting measure for the switches define the experiment. At inverse temperature β, integrating the field gives $w_B=e^{h_B}(\pi/\beta)^n/\det K_B$ and $P(B\mid L,m,s,U,h)=w_B/\sum_{B'}w_{B'}$. A spectator neutral field has unit transport. Independent identical copies raise the field factor to the copy count. The geometry record is three simultaneous bits, with

$$
R=\frac{P_{111}P_{100}P_{010}P_{001}}{P_{000}P_{110}P_{101}P_{011}},\qquad Df=\sum_B(-1)^{3-|B|}f_B .
$$

Thus $\log R=D\log P$. D removes any explicit h built from constants and one- or two-switch terms, even with unequal coefficients. The interval histogram is affine in these bits because all nontrivial intervals lie inside one arm except for the common spanning interval whose size is fixed. A cycle weight exponential in cycle rank also cancels. For fixed-range interactions whose support misses at least one edit, the same argument applies termwise. It need not apply to arbitrary nonlinear functions of histograms, to a shared endpoint of all three edits at L=0, to a three-body bias, or after unobserved states have been summed out. A hidden binary mixture already defeats the general inference, as in the sharedBit solver case.

## Transfer from separately clamped arms

Measure each arm's two forces at independent unit endpoint displacements. In a gauge with the phase on the final bond the reduced stiffness has diagonal d and off-diagonal $-gU$. Put $w=2+m^2$. Eliminating the internal two sites gives Dirichlet determinant C and entries

|Setting|C|d|g|
|---|---|---|---|
|Chain|$w^2-1$|$1-w/C$|$1/C$|
|Diamond|$w^2$|$2-2/w$|$2/w$|

Add one edge at each end. The old ports now have diagonal $t=d+1+m^2$. Inverting this pair with determinant $r=t^2-g^2$ gives new $(Cr,1-t/r,g/r)$. After L steps let $u=m^2+\sum_i d_i$. Eliminating the three interiors and then the endpoints gives

$$
\det K=\left(\prod_i C_i\right)\left[(u+s)u-|\sum_i g_i U_i|^2\right].
$$

Only the bracket survives D. This supplies a prediction from linear response without a fit to joint frequencies. For zero mass $d_i=g_i$ equals $a=1/(2L+3)$ or $b=1/(2L+1)$. With flat phases $R=a(a+2b)^3/[b(2a+b)^3]<1$. With phases spaced by 120 degrees R exceeds unity precisely for $s<3\sqrt{ab}$, as shown by the [independent factorization](review_math.md). L=0, s=1 give **343/375** and **1331/1296**. The phase reversal need not persist with increasing L.

The [62 sets](exact.dat) cover 496 full determinants. All agree exactly with the reduced calculation. Third-root phases use an integer two-dimensional representation, taking the positive square root of the doubled determinant after clearing denominators. Site gauge changes through L=2, arbitrary pair factors, pure cycle penalties and one to three copies pass the [checks](junction.log). At L=8, s=1 the flat absolute log signal falls from .00010182 at m=0 to 4.54e−8 at m=1/4 and 1.97e−22 at m=1.

## A blind population check

[Local sweeps](sample.cpp) update relative field coordinates with bottom fixed to zero after factoring out the common translation. At β=1 each free scalar has conditional mean equal to its neighbors' mean and variance $1/(2\,\mathrm{degree})$ per real coordinate. Each bit samples its conditional logistic law from the changed local energy and the single-arm weight $C\sqrt{g}$. Each conditional update preserves the stated density in either sweep direction. This is a classical heat bath with work and charge exchange. The stationary law need not describe autonomous dynamics on a causal order.

|L|Predicted log R|Synthetic mean ± 95% half-width|Sign resolved|
|---:|---:|---:|---|
|0|−.089196|−.088996 ± .005372|Yes|
|1|−.009663|−.001193 ± .021642|No|
|8|−.000102|.027008 ± .069715|No|
|32|−.0000021|.015163 ± .039282|No|

The [four independent starts](sampler-plan.md) supply the t intervals, with 1.5 million retained sweeps each at L=0. All eight probabilities, equipartition, end variances, log ratios and mixing diagnostics meet the [registered gates](diagnose.log). All retained sweeps emit a complete setting. There are no revoked or unread records in the simulation. The start, averaging window, reset, thermal standard and label detector are externally provided. A physical apparatus needs an independent log of preparation failures and missing readouts. Setting-dependent detection efficiency contributes D of its log. A joint detector bias can fake the signal. The signs for spatially separated edits remain unresolved by direct sampling.

## Physical challenges

* The [mathematical review](review_math.md) constructs a local finite alphabet with hard constraints that sums to det K and cancels the classical signal for arbitrary L on this family. Its force law at fixed geometry is identical. It uses bidirectional cover constraints. This blocks any claim that locality selects the measure. The [spectral test](spectral.md) asks more of the same rival.
* Add momenta and hold total energy E=8 fixed. For one complex field there are 4n real phase coordinates. Scaling to the spherical shell gives density proportional to $(E-V_B)^{2n-1}/\det K_B$ above threshold. The available-energy factor cancels against an identity-stiffness reference with the same exponent and bias. At L=0 with $V_B=|B|$, the raw R is .816711, the double ratio .914667 and a reference exponent larger by one gives .921600. [Exact calculations](resources.log) include L=1,2,8.
* Energy alone is insufficient for an isolated preparation. The [physical review](review_physics.md) finds that fixing the conserved global charge at zero changes the sign even for identical mechanical couplings. At s=42/25, L=0 and the twist, Arb bounds place the unrestricted log ratio at +.00152857345 and the neutral one at −.00043207051. Distinguish the two by logging charge transfer. A local gauge constraint would require additional degrees of freedom.
* Time and distance separate. In [resources.py](resources.py), L=0 settings 000 and 100 both have longest path three, yet their effective resistances are 1 and .6. The flat top response to unit bottom-to-top current follows by inverting the grounded matrix or adding conductances. It is invariant under simultaneous relabeling. A chain of r edges has gradient magnitude $1/r$ per unit displacement, while a diamond splits its net current equally. These are operational network lengths in unit-link conventions. Rescaling stiffness and thermal energy together preserves the classical records while changing dimensional resistance. Multiplying inertia by four doubles both periods and preserves the same position and switch records. The first two periods at 000 are 20.7431 and 6.28319 in supplied units. A causal ordering, an oscillator period and the bath's arrow are distinct inputs or observables.

## Can pairwise loop spectra miss gauge information?

Yes. Use the three-component field with transport $(I,Z,X)$ versus $(I,Z,Z^*)$, where $Z=\mathrm{diag}(1,\omega,\omega^2)$, ω is a primitive cube root and X cyclically permutes colors. Each relative transporter has determinant one, cube one and zero trace, hence the same eigenvalue triple. Only the first triple fails to commute. Write $A=xI+yZ+zU$, $h=x+y+z$, $t=h(h+s)$ for the three conductances x,y,z and the last transporter U. The boundary determinant is $\det(tI-AA^*)$. With $Q=x^3+y^3+z^3$, its noncommuting value minus commuting value is

$$
(Q-3xyz)^2-Q^2+6xyz\,h\,t .
$$

The preliminary hand calculation using only det A missed the last term and failed. Expanding the cubic, the traces of $AA^*$ agree but the second elementary coefficients differ by $6xyzh$ from the trace of its square. The corrected identity passes all [exact matrix and permutation checks](gauge.py). The original prediction of unequal R passes all eight L and grounding cases. The log contrast is −.0359762 at L=0,s=1. For an annealed Abelian comparison, average the inverse determinant over two independent relative Haar phases before taking D. At L=0 the log ratio becomes −.0387495. [96 and 192 nodes per angle](gauge.log) agree within tolerance at all three sizes. These are fixed or integrated backgrounds on a finite network. Neither confinement nor a dynamical Yang–Mills vacuum has been derived.
