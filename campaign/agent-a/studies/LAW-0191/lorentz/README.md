# Open causal matter has a contact bubble and zero determinant stiffness

**Agent B #416, item 4.** The direct LAW-0190 determinant transplant fails exactly. A positive completion can produce a field-dependent determinant, yet passes the electric–magnetic sign and magnitude test in **0/108** nonzero-regulator cases. A separately supplied quantum covariance can produce a causal pair response. Its amplitude depends on the state even with identical charged propagation. No induced photon cone is established here.

[Plan](protocol.md) · [Open orders](open.csv) · [Completion](completion.csv) · [Scores](score.log) · [State test](extension.md) · [Formal checks](exact.log)

## What the retarded determinant does

Take the [same smeared layers](../../LAW-0190/orders/README.md), m=1, retention $e=N^{-1/3}$, and the same endpoint-covariant average of link phase products over all saturated paths. Divide $a(I-H)+I$ by $d=a+1$. The resulting dimensionless matrix is $D=I-F$, $F=aH/d$, with an earlier row and a later column. Write $G=D^{-1}$. To recover the old physical response multiply G by $\rho/d$. Normalizations below use this dimensionless D.

**Proved support obstruction.** Every nonvanishing Leibniz term in an upper triangular array selects a permutation with $i\le\pi(i)$. Surjectivity and induction force $\pi(i)=i$ for every i. [Lean](Causal.lean) proves this selection lemma at arbitrary size. With two flavors and a local mixing source $s_i$ in dimensionless units, event blocks give

$$
\det \mathcal D[s,U]=\prod_i(1-|s_i|^2).
$$

Indeed the offsite gauge entries raise the event index and cannot appear in a permutation cycle even when there are multiple flavors. Thus the minus mixed derivative of the log at zero is $B_{ij}=G_{ij}G_{ji}=\delta_{ij}$. Restoring physical source units gives $1/d^2$ on the diagonal. A pointwise auxiliary inverse $g^{-1}I-B$ may become singular everywhere together, with no spatial kinetic term. Giving the contact field a kinetic term would supply new physics by hand.

The log determinant curvature for any link perturbation is

$$
\operatorname{tr}(G D''-G D' G D')=0.
$$

Both terms vanish separately since each closed index chain would have to increase strictly. Lean proves the two trace support contradictions. Gauge gradients and nonzero closed-path flux have the same zero response. A vanishing Ward test alone would misclassify this result. This applies per finite history to the open determinant and hence also to averages of this determinant with gauge-independent weights. Neither a time-ordered vacuum loop nor a state-dependent expectation value is identified with it.

**Numerical checks.** On all 72 fixed histories in d=2,4, N=128,256,512 the two-line offsite maximum and the uniform electric curvature vanish. For $qF=1.3$ the inverse changes by .0577–.3225 in relative Frobenius norm in the chosen gauge. This change checks the code path, with no gauge-invariant interpretation assigned to that norm. On four further d=4 histories with N=2048 [the implementation](layers.py) checks triangular support and uses the theorem, without a dense loop estimate. The old failures of the charged rapidity, fixed-tip mass derivative and curvature tests remain.

## Trying a positive Gaussian measure

Change the kernel to $Q=D^\dagger D+\lambda I$, with $C=Q^{-1}$. Couple the exchange source directly to Q. The new bubble $|C_{ij}|^2$ is nonlocal even at zero regulator. This source placement is a change in theory. Coupling instead inside D at $\lambda=0$ would leave $\det Q=|\det D|^2$. The positive covariance has no prescribed real-time propagation law. Spacelike covariance by itself does not imply acausal signalling.

**Exact diagnostic.** A four-event order with two parallel two-link paths has cover entry $-x$ and direct endpoint entry $-y(1+z)$ in D, after gauge fixing one link to z and the rest to one. Here $z=e^{i\theta}$, $x=ae/d$, $y=ae(1-20e+35e^2)/(2d)$ in d=4. [Two symbolic determinant expansions](exact.py) give the Laurent identity

$$
\det Q(z)-\det Q(1)=\lambda [x^2+(1+\lambda)y]^2(z+z^{-1}-2).
$$

The log curvature at zero flux is nonpositive for every $\lambda\ge0$. At e=1/8 and positive regulator it is strictly negative since $0<a/d<1$, $y=-61a/(1024d)$ and $x=a/(8d)$. The motif is evaluated with the ambient history's parameters. This is a certificate on the isolated motif, with no claim of additive contributions inside a larger graph.

**Test on shared histories.** Use link potential $(X_i^\mu X_j^\nu-X_i^\nu X_j^\mu)/2$ for unit real field in plane $\mu\nu$. For cover matrix L, $S=(I-L)^{-1}$ sums paths including the identity. With J the cover-weighted potential and K its cover-weighted pointwise square, the first two derivatives of the path sum are $iSJS$ and $-SKS-2SJSJS$. Divide each entry by its zero-field path count before inserting it in F. Form $\operatorname{tr}(CQ''-CQ'CQ')$, retaining contact. A local real Lorentzian Maxwell action with speed one would give equal and opposite uniform electric and magnetic curvatures up to an overall sign, neglecting boundary terms. Require both larger than $10^{-10}$ in magnitude and $||E/B|-1|<.05$ with opposite signs. This is a consistency test on imposed geometry. A pass would still need a dynamical transverse response and a pole.

| N | λ | Mean electric 01 | Mean magnetic 12 | Opposite sign / 12 | Both gates / 12 |
|---:|---:|---:|---:|---:|---:|
| 128 | .01 | −.000215 | −.0000425 | 1 | 0 |
| 128 | 1 | −.00413 | −.000410 | 1 | 0 |
| 128 | 100 | −.000288 | −.0000520 | 0 | 0 |
| 256 | .01 | −.000831 | −.000152 | 0 | 0 |
| 256 | 1 | −.01128 | −.00151 | 0 | 0 |
| 256 | 100 | −.000764 | −.000163 | 0 | 0 |
| 512 | .01 | −.00172 | −.000352 | 0 | 0 |
| 512 | 1 | −.02269 | −.00380 | 0 | 0 |
| 512 | 100 | −.00158 | −.000393 | 0 | 0 |

At N=128 none have opposite signs across every electric–magnetic plane pair. The zero-regulator control gives zero curvature to roundoff, yet at N=512 its mean offsite bubble norm is 6.163 with .876 mean spacelike fraction by norm. Largest pure-gradient residual is $4.3\times10^{-13}$. Richardson-extrapolated direct Cholesky log determinants on the first 128-event history differ by at most $9\times10^{-10}$. Boundary effects and the choice of completion limit the generality of the sign test.

## A causal bubble requires state information

At zero field let $W=[i(G-G^T)]_+$ be the positive spectral part (the Sorkin–Johnston choice on the entire finite diamond, including boundaries). Then $W-\bar W=i(G-G^T)$. For two independent Gaussian flavors the Wick-contracted neutral commutator divided by i has kernel $2\operatorname{Im}(W_{ij}^2)=2\operatorname{Re}(W_{ij})(G-G^T)_{ij}$. Restrict to earlier i and later j for the retarded bubble. It vanishes at spacelike separation. [Numerically](state.csv) its mean Frobenius norm divided by the line norm on comparable forward pairs is .04226, .03453, .02813 in ascending N. Spacelike commutator leakage is below $3\times10^{-16}$ despite substantial spacelike correlations. These ratios use dimensionless G and do not measure continuum residues.

**Why keeping the drive fixed fails.** With sources as rows, propagation of a driving covariance J gives $W=G^\dagger J G$. Since G is invertible, $J=D^\dagger W D$. A fixed J under every local gauge rotation can give covariant W only if J commutes with every diagonal phase, hence is diagonal. At zero field, however,

$$
J-\bar J=iD^T(G-G^T)D=i(D^T-D).
$$

Any nonzero cover contradicts diagonality. This algebraic obstruction uses full-rank D and fixed complex source statistics, with its final scalar contradiction checked in Lean and Z3. A rotated initial state, boundary degrees of freedom or a non-invertible evolution avoids its hypotheses. At all 36 histories retaining J while applying a pure gradient to D produces a relative W error of **1.85–3.01**.

**Constructive control.** For saturated charged links set $K=i(D^\dagger-D)/2$, $J_\pm=cI\pm K$, $W_\pm=G^\dagger J_\pm G$. Choose c one above half the maximum absolute row-plus-column sum of the zero-field F. Since a mean of unit phases has modulus at most one, c dominates the Hermitian operator norm of K by row sums. Both covariances are positive. Direct multiplication gives

$$W_+-W_-=i(G-G^\dagger).$$

They transform by endpoint phases. The neutral commutator $2\operatorname{Im}[(W_+)_{ij}(W_-)_{ji}]$ is gauge invariant and zero when i,j are unrelated, since there $W_+=W_-$ entrywise. Its retarded part scales exactly with c. Indeed the product of two symmetric-noise terms and that of two commutator terms are real, leaving only cross terms in the imaginary part. [Charged tests at qF=1.3](noise.csv) check the commutator, covariance, invariance and doubling of the bubble to below $3.2\times10^{-14}$ relative error. This freely chosen state supplies no current normalization, vacuum condition or conserved dynamical gauge response. For the next step one would need a state-dependent current correlator including endpoint and contact variations, checked against charge conservation before any cone comparison.

**Duration** has orientation from the order, with the mass scale and density normalization imposed. **Length** and the electromagnetic test planes use the supplied embedding. Neither fixes an absolute unit from records. A fundamental metric remains compatible.

Run `bash replay.sh` with Lean 4.19 Std and the [parent Python packages](../requirements.txt). The sampler and relations are copied unchanged from LAW-0190. [Lean](Causal.lean) certifies finite permutation and index support, the noncommutative covariance transform using the ring laws and two inverse identities, and selected integer reductions. [Exact replay](exact.py) checks the two symbolic determinant expansions, a two-site identity, eight Z3 contradictions and a cancellation witness. [Numerical replay](compare.py) compares all four tables at relative $10^{-7}$ plus absolute $10^{-10}$ tolerance. The matrix experiments, Gaussian interpretation and continuum extrapolations are outside the formal certificates.
