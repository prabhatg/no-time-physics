# When the number of sites changes

[Code](change.py) · [Deterministic results](change.log) · [Local proofs](Transfer.lean)

A fixed set of anchor labels identifies Hilbert spaces for the [three-cut experiment](cuts.md). Can an observer insert neutral sites and retain the same theory? Here we hold total length fixed and change only the resolution of an open chain. We use the centered **raw** electric rule, zero mass and the neutral sector. This is a separate test from advancing a slab clock.

## An exact obstruction

Split a link of length $a+b+c$ into three lengths $a,b,c$. Keep the old occupations. The new pair has occupations 10 or 01. Let $s=(-1)^i$ on the original link. Gauss fixes the two outer fluxes to the old integer L. The middle has L or $L-s$. Thus the old centered field $X=L-s/4+q$ stays on the outside and becomes $X\pm s/2$ inside. The additional electric energy is
$$\Delta E_\pm=\frac b2(1/4\pm sX).$$
A balanced insertion costs $b/8$ on average. This is electric work only. One branch can be free at special X. A normalized superposition preserves all inner products because the old occupations distinguish columns and the two new occupations are orthogonal.

Disjoint insertions commute when the controls depend only on the split link. The code compares two schedules. With overlapping refinements the two balanced maps have column overlap .5 and operator norm difference 1 in the example. These are different choices of refinement tree. Equality under reordering independent events does not imply independence of the tree.

**Lean obstruction.** Take coarse basis states connected by a hop on the split link. Their images live on disjoint sectors with old endpoint occupations 10 and 01. Every fine nearest-neighbor term leaves at least one of those occupations fixed. Thus the corresponding matrix element of $V^\dagger H_f V$ is exactly zero (Transfer.hop_missing, real entries, with the same support argument for complex entries). The coarse matrix element is nonzero. Adding a multiple of identity cannot repair it. Equivalently the mixed double commutator with the two endpoint densities vanishes only on the fine side, since those densities intertwine with V. This rules out exact instantaneous compression for embeddings retaining both endpoint labels. Dressed endpoints, longer hops and dynamics with memory remain open.

We diagonalized chains with 2, 4, 6 and 8 original sites, unit spacing, central bond split into thirds. For each old flux, maximize the ground-state overlap by aligning the two insertion amplitudes with the two overlap components for that flux. The resulting best squared overlaps range from .5525 to .8295 at sources 0 and .25. They use the target state in the optimization, so these are ceilings. Independently, let p and r denote the probabilities of exactly one occupied outer endpoint in the initial and target vacua. Splitting the inner product by this event and using Cauchy–Schwarz bounds the squared overlap by
$$(\sqrt{pr}+\sqrt{(1-p)(1-r)})^2.$$
For two sites at zero source the optimum is .55278 and the bound .55341. On longer chains the bound is loose. These finite open examples establish no asymptotic loss.

## Why the kinetic coefficient has this form

**Analytical, free one-particle problem.** Drop electric energy and onsite terms. Choose oriented imaginary hopping on the open chain, with magnitude $F(X,Y)=\kappa/\sqrt{XY}$ between neighboring site volumes. Write L,R now for the two *fine endpoint volumes* and A,B for the new cell volumes. Call the three hoppings u,v,w in order. Eliminate the internal pair from $zI-H$ by a Schur complement. Its internal determinant is $z^2-v^2$. At zero frequency the effective hopping magnitude is $uw/v$. The derivatives of the two diagonal entries are
$$Z_L=1+u^2/v^2=1+B/L,\qquad Z_R=1+w^2/v^2=1+A/R.$$
Normalize the field on each retained endpoint by the inverse square root of its Z. The squared effective hopping becomes
$$\frac{(uw/v)^2}{Z_L Z_R}=\frac{\kappa^2}{(L+B)(R+A)}.$$
L+B and R+A are precisely the old volumes. The neighboring exterior bonds also recover the old coefficients. Transfer.volume and Transfer.schur check the algebra with positive inputs and $k=\kappa^2$. The resolvent argument and normalization are analytical. The first omitted off-diagonal order is $z^2$.

**Conditional uniqueness.** Suppose the symmetric positive F depends only on the two volumes and must restore each exterior bond through linear order after every such split. With X the left exterior neighbor, this requires
$$\frac{F(X,L+B)}{F(X,L)}=\left[1+\left(\frac{F(L,A)}{F(A,B)}\right)^2\right]^{-1/2}.$$
For given L,B and any two positive X values choose a common exterior edge $0<d<2\min(X_1,X_2,L)$. Set $a=2L-d$, $b+c=2B$ with b,c positive, and $A=(a+b)/2$. Vary the edge preceding d to realize either X. The ratio is independent of X for any ordered pair of volumes. All columns of F are proportional, so symmetry gives $F(X,Y)=C f(X)f(Y)$. Substitution makes $h=1/f^2$ additive on the positive reals. Positivity makes it increasing, hence linear by rational approximation. This forces the geometric mean denominator up to normalization. Matching uniform hopping fixes $\kappa=1/2$. The argument assumes arbitrary positive subdivisions, vanishing onsite terms, symmetric nearest-neighbor coupling and restoration after field normalization. It does not select the electric weights.

**Numerical check.** Replace the 1.4 edge in (.8,1.4,.6) by (.19,.35,.11,.26,.49). Eliminate the four added sites directly and in three pair orders. Differences are below 1e−10. With the derivative estimated at ±1e−5 the normalized matrix discrepancy in Frobenius norm is below displayed precision at zero, .00006277 at .01 and .0040503 at .08. Reciprocal-edge hopping misses by .93165 at zero. This low-frequency agreement uses virtual excursions through new sites. It leaves open whether the interacting gauge field admits a local low-energy reduction with no new independently adjustable couplings.
