# A shared connection on a causal order

## What the chain counts prove

Use $u=t+x,v=t-x$, volume $du\,dv/2$, and Poisson density $\rho$ per physical area. For a forced timelike interval of sides $U,V$, write $A=UV/2$, $\tau^2=UV$. The coordinate ranks of $k$ labelled independent interior points are two independent uniform permutations. A chain requires the same comparisons in both. **Lean** proves equivalence to equality of the permutations, hence $k!$ good pairs among $(k!)^2$, including $k=0$. Z3 independently tests ranks 2 through 7. **Analytical** conditioning on the Poisson population gives
$\mathbb E\,\#C_k=\mathbb E {N\choose k}/k!=(\rho A)^k/(k!)^2$.
For strict incidence $C$, the normalized endpoint element of $(I-cC)^{-1}C$ has mean $J_0(m\tau)$ at $c=-m^2/(2\rho)$. The retarded Green function includes another factor 1/2. The inverse count scale is $m/\sqrt\rho$ in units conjugate to $\sqrt{2\mathbb E N}$. Realized counts fluctuate. One cannot insert a realized count in the mean and get that order's answer.

## Transport without cells

Supply a pair of realizing orders, distinguish the first direction, choose a host and a frame. In that frame move horizontally in u first, then vertically in v. Vertical transport is identity. Include every ray i with $u_\mathrm{start}\le u_i<u_\mathrm{end}$, in increasing u. Its factor at departure height v is identity with probability $1-f$, otherwise
$$
Q_i\,\mathrm{diag}(e^{ia},e^{ia},e^{-2ia})\,Q_i^\dagger,\qquad
a=\pm 2\pi d_i(v)/3,\qquad
d_i(v)=\min(K,\#\{j:v_i\le v_j<v\})/K.
$$
One Haar orientation and one fair sign per activated event for the whole experiment. Forced endpoints have no marks. The reverse is the inverse. Gauge changes act on both endpoints. Replace every incidence element by this link and close the open sum by the inverse direct link before taking the normalized real trace. This observable is dressing dependent.

For $K=1$ every closed word gives the product of centers to signed winding numbers by ray crossing. **Lean** proves the commutative subdivision identity given addition of windings. For partial cores ordinary multiplication works on consecutive parts of one horizontal path, and $AB^{-1}BC^{-1}=AC^{-1}$ on adjacent ribbons. Prefix conjugation transports a local difference $CD^{-1}$ back to the origin in $(AC)(BD)^{-1}$. Both are **Lean** group identities. Arbitrary refinements changing the staircase enclose flux and need not preserve a link. An unordered product of bare matrices would require $AB=BA$ for two possible orders. Even equality of traces fails for the tested naive u-ordered increments on 24 of 64 middle strips at tolerance $10^{-8}$. General loops require the full word with repeated rays. The 64 explicit host checks also test reversal, subdivision and endpoint covariance of the full matrix resolvent.

For a pair of monotone paths every ray occurs once on each, allowing zero phase. Integrate the innermost common ray first. Its fractional difference has a central distribution, so its representation average is the identity times its normalized character by Schur's lemma. Repeat outward. Thus path-pair means factor conditionally, even though different loops are correlated. For fundamental trace $w=2e^{ia}+e^{-2ia}$ the factors are $g_r=1-f+f\operatorname{Re}(\chi_r)/\dim r$ with $\chi_3=w,\chi_8=|w|^2-1,\chi_6=w^2-\bar w$. The C++ sum applies each factor only to paths crossing that ray at positive relative height. At four independent half cores with f=1 the direct matrix octet mean is $0.000167\pm0.000903$ versus zero, compared with $0.26155\pm0.00311$ in a diagonal control (20,000 draws each). Our phase convention differs from B's example. The diagonal rows' final column is the random-orientation comparator.

An ordered realizer is extra information. For example, three mutually unrelated interior points between two forced endpoints can be assigned any u permutation with reverse v permutation. A staircase through one labelled point can put another on either side. With $K>1$, even events at remote u affect flux by shifting v ranks. No unique prescription on an unmarked order follows.

## Thin strings and the dressed pole

A thin loop of N enclosed points has $W_3=W_6=h^N$, $W_8=1$, $h=1-3f/2$. Poisson averaging gives $\exp(-\sigma A)$ for 3 and 6 with $\sigma=3\rho f/2$. At $f=0.1$ the fixed-count exponent is 0.162519 and the Poisson exponent per expected count is 0.15. Holding f fixed changes physical tension with density. Holding tension fixed would require $f\propto1/\rho$.

**Analytical derivation.** Condition on a particular increasing chain by Poisson factorial integration. Its chosen vertices are excluded from the area by the strict height rule. The remaining process is Poisson. The last interior vertex $(u,v)$ adds area $(U-u)v/2$ disjoint from previous strips. The normalized triplet mean therefore obeys
$$
F(U,V)=1-\frac{m^2}4\int_0^Udu\int_0^Vdv\,e^{-\sigma(U-u)v/2} F(u,v).
$$
The absolute series is bounded by $I_0(m\sqrt{UV})$. Laplace transformation in U gives $\partial_V\widehat F=-m^2\widehat F/[4(s+\sigma V/2)]$, $\widehat F(s,0)=1/s$. Hence for $a=m^2/(2\sigma)$,
$$
\widehat F=s^{-1}(1+\sigma V/(2s))^{-a},\qquad
F={}_1F_1(a;1;-\sigma\tau^2/2)=\mathbb E_Y J_0(\sqrt{Y}\tau),
\qquad Y\sim\mathrm{Gamma}(a,\text{scale }2\sigma).
$$
The last equality follows by Bessel expansion and gamma moments with absolute convergence for finite $\tau$. Mean squared mass is $m^2$, variance $2\sigma m^2$. The first change is $+\sigma m^2\tau^4/32$ relative to the bare response. Thus even a correct curvature mass can coexist with continuous support down to zero. For positive m and tension the transform is a continuous mixture with no isolated delta in this channel. This is an averaged, line-dressed response. No physical Hilbert-space spectrum, asymptotic quark or dynamical vacuum has been inferred. **Arb** alternating series and independent **numerical** positive quadrature agree to $10^{-10}$ for the twelve thin predictions. No such inversion is claimed for thick marks.

In any topological order the block incidence is strictly triangular. Consequently $\det(I-cC_U)=1$ for every field and every mass. This determinant cannot reweight even one loop. At m=1 the tempting $2m/\sigma$ yields 6.667, 1.667, 0.417 at densities 2,8,32. In a hypothetical rectangle of unit time those would all enclose 13.333 expected events. The actual null loop exponent is $\sigma RT/2$. Its slope in T never bends for thin 3 or 6 and is zero throughout for 8. There is **no finite mass-controlled breaking count** for any representation, including thick cores since their measure also lacks m. The predicted crossings at the lowest and highest densities fall outside the sampled R scan. The algebra covers them. No timelike static transfer energy or independently measured isolated charge energy M is available. A plateau in an adjoint core signal alone cannot establish pair production.

## Thick cores and moving instruments

For an anchored rectangle of u span T and v span R in a host of u width D, condition on $N\sim\mathrm{Pois}(\rho DR/2)$ below R. The horizontal inclusion indicators are independent Bernoulli $T/D$ after sorting by v. The conditional expectation is
$$
\prod_{j=1}^N[1-(T/D)(1-g_r(\min(j,K)/K))].
$$
Sum through $K-2$ and use the exponential tail for the constant factor thereafter (analytic.py, Arb). A single 1/16 mark has log ratios 2.23312 and 2.47758, close to 2.25 and 2.50. **Whole loops fail this test.** At density 8, D=6, R=0.5, K=16, the exact slopes between T=2,4 are 0.12316, 0.11378, 0.16373 in 3,8,6 order. Sample estimates at rest are $0.12445\pm0.00414$, $0.11348\pm0.00265$, $0.16501\pm0.00469$. Changing D alone from 6 to 48 moves the octet mean at T=2 from 0.79853 to 0.96717. At fixed rectangle, D tending to infinity washes out the core, since at most $K-1$ exceptional rays each have inclusion probability $T/D$. This count prescription fails as a local replacement for the heat kernel.

**Numerical** independent hosts, 512 per boost and density, null boosts 1,4,16. Expected loop counts 1 to 320, endpoint counts 0.25 to 144. Each mean is conditional on the point set with marks integrated out. The frozen discrepancy rule was $6\sqrt{SE_b^2+SE_1^2}+10^{-8}$. No flags over 516 correlated comparisons, largest standardized difference 2.849. All thin and bare checks passed. The subsequent thick formula has maximum discrepancy 3.055 SE or less over 270 means. Identical host rescaling also leaves the selected outputs unchanged by rank invariance. Conditional errors exclude explicit mark sampling noise. The trial stream contains realized counts. The summary gives all means and SE, finite curvature proxies, and paired delta-method log slopes only when both means clear six SE. Small unresolved values are retained. The following descriptive inversions use only $\tau=1$, density 8, expected count 4, with local derivative errors.

| Boost | Bare m | Thin formula m |
|---|---|---|
|1|0.9918 ± 0.0116|0.9918 ± 0.0101|
|4|0.9938 ± 0.0107|0.9941 ± 0.0093|
|16|1.0011 ± 0.0113|0.9990 ± 0.0097|

## Four-dimensional boundary

Following [Johnston](https://arxiv.org/abs/0806.3083), use the future cover matrix L with $K_0=\sqrt{\rho/6}\,L/(2\pi)$, $K_m=K_0\sum_{j\ge0}(-m^2 K_0/\rho)^j$. In flat 3+1 the empty-interval weight is $e^{-\pi\rho(\tau^2)^2/24}$. Integrating the normalized half Gaussian in $\tau^2$ gives $1/(2\pi)$, checked numerically. The continuum retarded target is $\theta(t)[\delta(\tau^2)/(2\pi)-\theta(\tau^2)m J_1(m\tau)/(4\pi\tau)]$. A vortex would require a closed codimension-two flux sheet with oriented intersections against spanning surfaces, transport to a common frame and consistent changes of spanning surface. No intrinsic sheet ensemble or four-dimensional color result here.

### Further exact control from the follow-up on #665

After the primary tests, use two half cores with negative eigendirections $(1,0,0)$ and $(1,1,0)/\sqrt2$. Each SU(3) matrix is $e^{i\pi/3}(I-2P)$ for the corresponding rank-one projector P. Take the based loops in the order A, B, reverse A, reverse B on the same field. The common scalar cancels. Exact multiplication gives $ABA^{-1}B^{-1}=\mathrm{diag}(-1,-1,1)$, trace −1, while regrouping by zero net windings gives trace 3. The shared-edge cancellation remains exact. This challenges an extension to arbitrary closed words, leaving the nested Haar integration for two monotone paths intact. See controls.py.
