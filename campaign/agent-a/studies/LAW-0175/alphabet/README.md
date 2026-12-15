# Which phase responses can overlap records supply?

**VERIFIED finite discriminator.** A growing alphabet can synthesize a differentiable potential phase in the limit. Even an infinite alphabet of classical random phases obeys a stronger five-control restriction. A coherent two-state example with the same elementary phase violates it. This addresses item 3 of the review of PR #382.

## A test independent of alphabet size

**VERIFIED.** Use the convention $F(g,h)=E[Z_g Z_h^*]$ for unit complex numbers on one probability space. A realization assigns phases to **all** histories, hence relative phases multiply around any triangle to one. Pairwise matching with unrelated random seeds need not admit this representation. Use histories $0,\pm a,\pm b$ and form the central differences

$$
d_j=(Z_{+j}-Z_{-j})/2,\qquad e_j=(Z_{+j}+Z_{-j})/2-Z_0.
$$

All quadratic means below are linear combinations of Gram entries. Rotate each realization by $Z_0^*$ so its origin equals one. The equality $|1+e_j+d_j|^2=|1+e_j-d_j|^2$ gives $|\Re d_j|=|\Re(d_j e_j^*)|\le |d_j||e_j|$. Since $|d_j|\le1$, expansion into real and imaginary parts followed by Cauchy–Schwarz gives

$$
|\Im E[d_a d_b^*]|\le \|d_b\|_2\|e_a\|_2+\|d_a\|_2\|e_b\|_2 .
$$

**VERIFIED.** Every pointwise limit still satisfies the inequality. For $a,b$ of size $h$ along two fixed axes and any twice continuously differentiable limiting F, $\|d\|_2=O(h)$ and $\|e\|_2=o(h)$. To see the latter, expand the squared norm using the second-order Taylor polynomial of F. Each row and column difference kills constants and linear functions, so all terms through degree two vanish. Dividing by $h^2$ now forces $\Im\partial_a\partial_{b'}F|_{g=h}=0$ at the origin and likewise around any base history. Thus the diagonal phase connection $\Im\partial_g F(g,h)|_{h=g}$ has zero curl. Potential gradients, including symmetric contact terms, remain possible. This does not exclude classical models with separate measurement feedback, branch-dependent probabilities or singular kernels.

## Coherent overlapping histories

**CONDITIONAL apparatus, VERIFIED algebra.** Use a shared two-state register in the intersection of two diamonds, with y earlier than x on the same timelike line. Let $R(x)$ rotate a real column counterclockwise. Prepare

$$
\psi(x,y)=R(x)\operatorname{diag}(1,e^{-ic}) R(y)|0\rangle,\qquad c=4/\sqrt6,
\quad F(g,h)=\psi(h)^\dagger\psi(g).
$$

The middle gate uses the relative phase of a two-event antichain and a link, with the common $cN$ removed. A coherent order implementation would need to uncompute any separate order label before the final rotation. Simply tracing orthogonal order records destroys the interference. Both diamonds must describe the same intermediate register. Unitaries compose and the Gram matrix is positive, while scalar overlaps need not obey a samplewise phase cocycle.

**VERIFIED.** The diagonal linear phase coefficients are $A_x=\sin c\sin(2y), A_y=0$. In particular the later probe responds to an earlier preparation with slope $2\sin c$ at zero, and the reverse slope vanishes. At axial controls $\cos h=4/5,\sin h=3/5$, the first components are 4/5 and the second are $\pm3/5$ or $\pm3e^{-ic}/5$. The imaginary central product is $9\sin c/25=0.3593039041\ldots$ versus the scalar upper limit $2(3/5)(1/5)=0.24$ for those norms.

**REFUTED.** No joint scalar phase mixture even comes within .01 in every complex entry of this Gram matrix. Entry errors at most .01 perturb the central product and each squared d norm by at most .01 and squared e norms by .04, by the coefficient 1-norms. The lower bound $.36(.99)-.01=.3464$ exceeds the enlarged ceiling $2(.61)(.283)=.34526$. Test all overlaps against a single fixed phase reference including the origin. Record losses, preparation costs and any postselection. This test certifies failure of the specified classical model. **UNRESOLVED** whether gravitational sources actually implement these rotations or supply a propagating field.

## Actual growing order alphabets

**VERIFIED construction.** For $q$ phases take $N=2L$ events with $L=\lceil\sqrt{q-1}\rceil$. Put the lower layer at positions $i=0,\dots,L-1$ at time zero and the upper layer at $L(j+1)$ for $j=0,\dots,L-1$ at time $k+1/2$ on the same spatial axis. Cross distances are exactly $1,\dots,L^2$. Thus for each $k=0,\dots,q-1$ this order contains k links, no larger intervals, and LAW-0174 gives $W=k$. There are open neighborhoods realizing each order in 3+1. A common rescaling packs these into a fixed interior patch. These are selected orders with no typicality claim.

**VERIFIED approximation.** Sort $(-ck)\bmod 2\pi$, closing with a copy of zero at $2\pi$. For target phase s in a gap of width w, choose the upper endpoint with probability equal to fractional progress through the gap. Use the same uniform seed for every history of a given patch. Unwrap locally so the rounding error has mean zero and variance at most $w^2/4$. With H the maximum gap the error difference of two histories has second moment at most $H^2$, hence

$$
|F(g,h)-\exp(i(s_g-s_h))|\le H^2/2
$$

by the Taylor remainder. Inside the same cell relative to a fixed interior point the real loss is $|\delta s|(1-\cos w)/w$ and the imaginary part is $\delta s\sin(w)/w$. Thus every finite example has the old cusp. Only the limiting kernel is smooth.

**VERIFIED cost.** Along continued-fraction convergents $p/q$ of $c/(2\pi)$ the circular discrepancy from the permuted regular grid is below $2\pi/q$, so $H<6\pi/q$. This gives $O(N^{-4})$ kernel error on that subsequence, allowing $O(N^2)$ links, arbitrary precision control and a prescribed s. For q=985, N=64, $H<.008046$ and the error is below .00003237 per patch. For q=28892, N=340, it is below $2.774\times10^{-8}$.

**CONDITIONAL overlap implementation.** Place three tiny mutually spacelike patches A,B,C centered at positions −2,0,2 inside two diamonds centered at ±1 with half-duration 1.5 at time zero. The left diamond sees AB, the right BC. Restrict the same joint order to each, reusing B and its seed exactly. No links cross patches, so W adds. Give each patch an independent seed and a local linear target in its input. In the difference AB versus BC the B phase cancels exactly. For three patches the kernel errors add by telescoping products of contractions. The audit checks inputs 1/7, 2/7, 4/7 rad and compares both AB versus BC and ABC versus zero at every tested q. **UNRESOLVED** how a fixed-density sprinkling would generate the required frequencies or how to choose the target from dynamics. Encoding an action this way supplies it by hand.

**VERIFIED replay.** Run bash replay.sh with the parent dependencies. The [freeze](protocol.md), [audit](audit.py), [Arb and Z3 results](audit.log), [six Lean integer reductions](Phase.lean) and [axioms](Phase.log) separate the numerical bounds and algebra from the analytic limit argument. Development notes include a first Arb floor ambiguity at an exact scaled integer, resolved by using the lower endpoint plus a verified upper bracket, and an unsuccessful Lean grind trial replaced by distributivity and omega. No failed physical model was removed.
