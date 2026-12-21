# Does a causal order select a matter action?

[Forecast](boundary-plan.md) · [Lean](Work.lean) · [Arithmetic witnesses](gates.log) · [High-scale intervals](envelope.log)

## What would count as selection?

Fix an order, permissible dynamics and all non-target background assumptions. Let P be the nonempty space of admissible completions. A target x is selected if $x(p)=x(q)$ for every p,q in P. This is identifiability relative to a constant record. It implies identifiability from any observation law, which only compares p and q with identical laws. The converse fails even with a calibrated Bernoulli mark of probability $n/(1+n)$ for arbitrary nonnegative integer n. Lean proves these implications and the counterexample. Selection by the order requires justifying the entire restriction on P without putting the desired number in by hand. A unique function of freely supplied ratios is a conditional prediction.

|Earlier comparison|Free coordinate in a permitted pair|Possible discriminating measurement|
|---|---|---|
|[371](../LAW-0371/README.md)|Preferred-frame response absent or present at an unprobed velocity|Boost the source and receiving clock|
|[372](../LAW-0372/README.md)|Matched limiting cone, different higher momentum dispersion|Measure a second momentum|
|[373](../LAW-0373/geometry.md)|Density and compensated proper scale|Independent material standard or a law for marker creation|
|[374](../LAW-0374/units.md)|Gauge kinetic slope at fixed vacuum value|Excite the scalar and compare two transitions|
|[375](../LAW-0375/dynamics.md)|Response to an intervention absent in unforced growth|Switch the source|
|[376](../LAW-0376/sub.md)|Real contact polynomial at fixed cut|Calibrate a static response|
|[377](../LAW-0377/census.md)|Weight of the gravitational action at fixed signed matter count|Measure a geometry response|
|[378](../LAW-0378/current.md)|Integration constant at fixed current|Read background curvature with independent matter inventory|

'freeLever' and 'law371' to 'law378' use a product of real switches. Their witness is a unit change in just one coordinate, with the other coordinates fixed by 'other'. Each is an embedding of a separate completion choice. Theorems apply **if that pair is admitted**. They do not prove joint consistency of eight continuum theories, or imply that different alternatives have identical marked data. Density changes refer to log density. The census switch varies the added action coefficient, not particle multiplicity.

## Independent interactions that the order permits

Take a finite causal set with a specified geometric interval action, fields on sites, parallel transport along selected links, positive weights and a fixed retarded free scalar operator. At each site use the gauge invariant $x^2=H^\dagger H$ and a nonnegative gauge curvature statistic $f^2$ from a closed comparison of transport along two paths. A directed loop in a partial order is not required. In the continuum the electric and magnetic signs instead follow the Lorentzian action. Consider the local coefficient polynomial
$$
U=v+m x^2+g f^2+\lambda x^4.
$$
Here g denotes a kinetic coefficient proportional to the **inverse** gauge coupling squared, with the gauge connection convention held fixed. The coefficient m is a quadratic parameter. Add the same independent shift at each contributing site. At H=0 and trivial transport, shifts in g and λ cost nothing in U, while off that background the changes are $u f^2+w x^4$. Two positive kinetic choices and two nonnegative quartic choices are allowed. They already violate selection. A shift of v leaves the matter vertices unchanged. With gravity it can matter.

* A Benincasa–Dowker interval sum fixes a geometric functional once chosen. Adding either invariant preserves label symmetry. [Recent counting work](https://arxiv.org/abs/2505.22217) concerns that geometric functional.
* The Sorkin–Johnston positive spectral part fixes a **free** two-point prescription given the operator and measure. The scalar Hessian at zero sees no quartic. If a gauge covariance includes its full normalization, it already contains kinetic information. Interactions, loops and backreaction can change the measured state. We claim no equivalence of all quantum histories.
* A dimensionless link/site ratio is possible. Replicating a disjoint order preserves it. Subdividing an isolated cover by one vertex changes both counts by one and generally changes the ratio ('subdivide'). A scale, coarse-graining rule and mapping to a renormalized coefficient are necessary. This test does not prohibit a more restrictive growth rule.
* A signed particle count may fix a specified divergent or induced term with a chosen regulator. It leaves the finite local coefficient free. A renormalization scheme redefinition with observables held fixed is distinct from choosing different physical coefficients in one scheme.

This agrees with the limited scope of [de Brito, Eichhorn and Fausten](https://arxiv.org/abs/2305.07595), who studied how a causal-set-inspired propagator affects the quartic scalar Landau pole. A bound from modified running would be different from a uniquely selected initial condition.

## A stronger candidate and an exact obstruction

This comparison is exploratory, formulated after reviewing the running. Give the same real weights to a chiral anomaly census and to the gauge quadratic trace. The idea is that a single matter inventory might eliminate separate response functions. This extra equality of weights is a **postulate**. Ordinary anomaly cancellation does not require it. Compare the [spectral action](https://arxiv.org/abs/hep-th/9606001) and the [earlier anomaly analysis](https://arxiv.org/abs/hep-th/9506115).

Use GUT normalization $g_1^2=5g_Y^2/3$. Sum weights q,u,d,l,e over left-handed $Q,U^c,D^c,L,E^c$ representations, absorbing a positive common normalization. Their index vectors $(I_1,I_2,I_3)$ follow by counting hypercharge squares with 3/5 and fundamental nonabelian index 1/2.

|Representation|Hypercharge|Index vector|
|---|---:|---|
|Q|1/6|(1/10,3/2,1)|
|Uᶜ|−2/3|(4/5,0,1/2)|
|Dᶜ|1/3|(1/5,0,1/2)|
|L|−1/2|(3/10,1/2,0)|
|Eᶜ|1|(3/5,0,0)|
|Higgs with independent positive weight h|1/2|(3/10,1/2,0)|

For the fermions let $a=2q-u-d$, $b=q-2u+d$, $c=q-l$, $d_g=q-2u+d-l+e$. These are normalized cubic color, mixed color, mixed weak and gravitational-hypercharge anomaly sums. Setting them to zero forces the five totals equal. Cubic hypercharge then vanishes and extra global constraints cannot reverse the result. The exact identity is

$$10(K_3-K_1)=-a+8b+9c-6d_g-3h,\qquad K_i=1/g_i^2.$$

A positive scalar doublet therefore requires $K_3\le K_1$. Further, anomalies bounded in magnitude by r allow at most $2.4r$ of positive gap. This is a robustness inequality, not permission to violate gauge consistency. Lean 'anomalySum' uses indices multiplied by ten and 'positiveHiggs' includes h. 'defectBound' gives the error term.

Under the matched minimal Standard Model comparison, [Arb](envelope.py) gives $K_3-K_1$ between 1.5575 and 1.5816 over the declared two-error input box. Even a widened rectangle demands at least 1.46 of **relative additive correction** to the two inverse squared couplings. The direction alone excludes the rule in this class, regardless of the overall trace normalization. The zero-Higgs-weight prediction $\sin^2\theta_W=3/8$ at the cutoff also differs from the interpolated 0.4696–0.4712 (rounded). Positive h increases $K_2$ faster than $K_1$ and can move that angle, but worsens the color gap.

**What repairs it?** A fitted extra color kinetic term works algebraically. At $(K_1,K_2,K_3)=(2.64,3.91,4.21)$ choose all five weights 0.3675, h=6.35 and a color supplement 3.475. This witness spends the missing input. An independent kinetic trace can use unequal weights while physical anomaly multiplicities remain unchanged. Hypercharge-neutral colored real representations can also add color index without a chiral anomaly. They change the running if active, so their masses and couplings must be tested self-consistently. A sterile neutral singlet cannot repair this one-loop gauge index by itself. No dark particle or its abundance is implied.

Anomaly cancellation is not a full unification theory. A fixed gauge normalization relation would still leave the common magnitude open, and the onset of gravity need not coincide with the unreduced Planck scale. The next challenge is to predict a nonuniversal threshold from a specified matter dynamics without fitting the color supplement.
