# Order and count as clock and ruler

**VERIFIED limited recovery.** On the same 48 four-dimensional sprinkled diamonds of mean population 2048, the blinded readout got both durations and both spacelike separations within 25% on 41 sets. Only the order, marked pair identities, anchor membership and a hypothesis about dimension reach the estimators. No coordinates enter them. **REFUTED** A finite order with counts uniquely fixes distances or entails the earlier angular/radial law. **UNRESOLVED** Why the order would arise or whether physical apparatus can record these comparisons.

## One calibration on each set

**CONDITIONAL experiment.** [Local forecast](protocol.md) hashed before scoring. Take a Poisson sprinkling in an Alexandrov diamond from A to B of height T in flat 1+1 or 3+1 dimensions. Probe labels are inserted at fixed locations and are excluded from population counts. All measurements use exactly the same random points. T is one supplied duration unit. Equivalently choose T=1 and read only dimensionless ratios. The spacing of simulating coordinate ticks is inaccessible. A change of lengths by k with intensity divided by $k^d$ preserves the exact law of the order and counts.

**VERIFIED readout.** From the strict transitive order compute the longest chain length in links including the endpoints. Divide the temporal probe height by the full height H. The continuum basis for this ratio is the proportional growth of longest chains at fixed dimension and increasing density, reviewed in [Rideout and Wallden](https://arxiv.org/pdf/0810.1768). The unknown height constant drops out asymptotically. No finite-density bias correction is fitted. This measures proper time for aligned inertial endpoints. A moving clock along an arbitrary nongeodesic history needs intermediate records.

**VERIFIED rival.** Implement the future 2-link prescription of [Rideout and Wallden §V](https://arxiv.org/pdf/0810.1768#page=23). For each event f linked to both spacelike probes X,Y, minimize the longest-chain link distance from p to f over their common past. Average these minima over f and divide by H. Count the current probes in the chains. Neither A,B nor other probes serve as candidates. No common past or no 2-link is a miss. In a finite diamond the 1+1 intersection of the two future null boundaries is isolated, making this implementation especially sparse. These finite runs do not test the infinite-region limit.

## Direct count inversion

**VERIFIED continuum identity.** Following the causal overlap idea of [Boguñá and Krioukov](https://doi.org/10.1103/PhysRevD.110.024008), here is a direct asymmetric formula with a fixed tip A. Let l and m be the squared proper times AX and AY divided by T². Estimate each by its interval count fraction relative to the full diamond raised to $2/d$. Let P denote the common predecessor count fraction. Work in T units in the timelike plane spanned by AX and AY, using null coordinates with X at $(U_X,V_X)$ and Y at $(U_Y,V_Y)$, $U_X>U_Y$, $V_X<V_Y$. Then $p=U_Y V_X$, $l=U_X V_X$, $m=U_Y V_Y$, and the spacelike interval satisfies

$$
s^2/T^2=(l-p)(m-p)/p,\qquad 0<p<\min(l,m).
$$

**VERIFIED inversion.** In d=2 the intersection is a rectangle, P=p. In d=4 scale the plane coordinates by $U_Y,V_X$ to u,v in the unit square. At each point the allowed transverse region is a disk with squared radius p times
$$
\min\{uv,(L-u)(1-v),(1-u)(M-v)\},\qquad L=l/p,\ M=m/p.
$$
The null-coordinate Jacobian is p/2. To integrate subtract from 1/4 the two individual excess integrals $1/(6L)$ and $1/(6M)$, adding back their common excess. In $x=1-u,y=1-v$ the common excess is $\max(0,1-\max(x+Ly,Mx+y))$. Its integral is a third of the cut polygon's area by scaling the level sets. The polygon vertices are the origin, $(1/M,0)$, $((L-1)/(LM-1),(M-1)/(LM-1))$ and $(0,1/L)$. Dividing the resulting four-volume by $\pi/24$ gives
$$
P=\frac{p^2(3lm-2(l+m)p+p^2)}{lm-p^2},\qquad
\partial_pP=\frac{2p(l-p)(m-p)(3lm-p^2)}{(lm-p^2)^2}>0 .
$$
The upper endpoint limit is $\min(l^2,m^2)$. Thus the root is unique. Reversing the order gives a second estimate from B. Average the two squared distances. Empty overlap is failure, containment gives a zero boundary estimate. The derivative in l at fixed p,m is $2p^3(m-p)^2/(lm-p^2)^2$, nonnegative, and similarly for m. [score.py](score.py) brackets both square roots and p on a $2^{-100}$ lattice with monotone endpoint arithmetic. Every decision compares rational bounds on squared lengths. Fractions converge under continual uniform sprinkling by the law of large numbers. Continuity gives consistency for fixed interior pairs. Near null separation or a very small overlap conditioning worsens. The estimate is a spacelike geodesic interval, which only coincides with spatial distance in a simultaneous frame. It does not select a slicing.

## Blind results and challenges

**VERIFIED numerical counts.** [Generator and order processor](sprinkle.cpp) · [seeds](blind.py) · [per-set inputs to scoring](cases.csv) · [outcomes](score.log). T=2 in the generator. Temporal targets are .35 and .6 of T. Spatial squared targets are .09 and .15 of T². The second pair has unequal probe times. All labels are reprocessed after shuffling. The longest-chain recursion sorts by predecessor count and uses no time coordinate. Blind separation here is a software boundary between generator and deterministic estimator, with public targets. PCG64 generates Poisson counts. A separate mt19937_64 rejection sampler at spacing $10^{-8}$ approximates uniform points. Strict null ties are excluded. No cutoff in chain search, missed records or unsuccessful seeds discarded.

| d | Mean N | Chain hits /96 | Lens hits /96 | 2-link hits /96 | Missing 2-link /96 | All four chain and lens hits /48 |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 512 | 94 | 96 | 0 | 96 | 46 |
| 2 | 2048 | 96 | 96 | 0 | 96 | 48 |
| 4 | 512 | 75 | 84 | 48 | 21 | 22 |
| 4 | 2048 | 89 | 96 | 82 | 12 | 41 |

**VERIFIED scope.** The high-density 70% empirical screens pass. Strict improvement of 1+1 lens hits fails because both resolutions already hit the ceiling. The 2-link comparison includes non-outputs. Two pairs on one set are correlated. These are finite counts, not population confidence bounds. At high density, 4D chain time overestimates only 16 of 96 times. Biased readings, finite exposure and the cost of acquiring the whole order matter. Unobserved links or nonuniform intensity would require a new estimator.

**REFUTED uniqueness.** With only two unrelated interior events X,Y and the same anchor diamond, positions at t=0 with coordinate pairs (0,.5) or (0,.75) have the same labeled strict order, chain heights and counts but unequal spatial intervals. Small open neighborhoods preserve the relations. A dimension, shape and population model and enough records are indispensable.

**REFUTED angular/radial entailment.** On a fixed causal set, independent centered marks of variance one give increment variance exactly the count of the symmetric difference of predecessor sets for unnormalized sums. An equally calibrated rival uses one common stream indexed by the *number* of ancestors. Its sums match every nested one-line law but their increment variance is just the absolute count difference. At equal sizes it has zero transverse variation. Thus even perfect order and clock data require a local-mark hypothesis for the spatial prediction.

**VERIFIED stronger finite ambiguity.** In flat FLRW with comoving lookback x in [0,1], use
$$
a_0=(1+x)^{-1},\qquad a_1=a_0+x^2(1-x)(x-3/5)/8.
$$
Both are decreasing in x and give the same causal order, H₀=1, endpoint z=1 and total comoving-observer proper duration since $\int_0^1(a_1-a_0)dx=0$. Yet $H D_M=-xa'/a^2$ at x=1 is 1 versus 6/5. Every realizable finite strict order away from ties on this patch has positive support in both uniform physical-volume sprinklings. They have different count **distributions**, so additional data and known constant density can discriminate them. Allowing the intensity to vary inversely as $a^4$ would match even the conformal-coordinate sampling laws. The [earlier angular/radial result](../../LAW-0167/local/README.md) is the Alcock–Paczyński ratio under the stated continuum propagation and local noise law. It does not follow from the order-only definition. The order readout has no emitter velocities, photon energies or sky directions. Neither the duration nor the spatial estimator establishes an ontology.

**VERIFIED replay.** Run bash replay.sh here using g++ 14.2.0, Python 3.12, NumPy 2.3.5, SymPy 1.14 and z3-solver 4.15.4. [Algebra](algebra.py) checks the symbolic derivatives, integrals and two continuations. Eleven [Z3 checks](algebra.log) cover cleared implications. The geometry and consistency arguments are analytical. No cosmological history was used to set the scoring tolerance.
