# Sharp resource and spectral tests

Use p=5, integer stock 0 through 15, and a completed-return measure throughout. These refinements arose in mathematical adversarial review. They constrain an ideal family of sources without assuming that the label choices are independent.

## Can a bounded store exist at all?

For a finite strongly connected graph where every directed walk is allowed, label each edge by $d(e)=8H(e)-5$. Three conditions are equivalent.

1. Discrepancy sums are uniformly bounded on all walks.
2. Every directed cycle has zero sum.
3. There is a vertex function s with $d(e)=s(\mathrm{tail})-s(\mathrm{head})$.

A nonzero cycle can be repeated. Conversely take s equal to minus the discrepancy accumulated from a fixed root. Closing two paths by the same return path proves independence of path. The representation telescopes, and two solutions differ by a constant. Therefore minimum storage is $\max s-\min s$ in the stated token units. This is one route from a claim about all possible records to a testable physical inventory. A single invariant average cannot establish that claim.

The main graph has 16 vertices and 24 edges. Each residue mod 8 can reach both layers over a full circuit because it traverses both kinds of switching opportunities. Z3 checks a potential of span 15 exists and none of span 14. The [37 simple cycles](cycles.csv) are also enumerated independently. In restricted graphs a particular orbit can need less storage.

## An exact spectral interval

For an invertible stationary history let μ be the spectral measure on the unit circle of $H-5/8$ with total mass equal to its squared norm. Since the signal is $(I-U)S/8$, the spectral theorem gives

$$\int_{z\ne1}\frac{d\mu(z)}{|1-z|^2}=\frac{\|S-\Pi S\|_2^2}{64}\ \in\ \left[\frac{21}{256},\frac{85}{256}\right].$$

The integrand excludes invariant mass. For the lower bound, on each ergodic component the residues of S mod 8 are uniform because the transition adds five cyclically. For any center the nearest representatives of the eight residue classes are eight consecutive integers up to a tie. Their minimum mean squared deviation over centers is $(8^2-1)/12=21/4$. Taking mixtures cannot reduce this conditional minimum.

For the upper bound use the integer potential listed in [the certificate](certificate.csv), with values at stocks 0 through 15 in order

$$h=(164,168,84,160,132,24,84,48,36,8,84,0,4,120,84,144).$$

On every edge $s\to t$, $(2s-15)^2-85\le h(s)-h(t)$. Taking the stationary expectation gives $\mathbb E(S-7.5)^2\le85/4$. Projection onto the invariants minimizes mean squared deviation and improves that bound. The cycles of stocks (0,5,2,7,4,1,6,3) and (0,5,10,15,12,9,6,3) attain the lower and upper endpoints. [Spectral code](spectrum.py) enumerates all 256 choices of representatives, checks all edges and compares Fourier sums with exact variances. This concerns event frequency, with no units of inverse seconds.

## Exact worst-case variance of the next block count

Write $N=8k>0$, $D_N=K_N-5k$. The exact upper bound is

$$\mathbb E D_N^2\le1-1/N.$$

This applies at a stationary starting return. Conditioning on a selected rare history can increase the value to one.

**Proof.** Call a position t a zero when $s_t=s_{t+N}$, equivalently $D_N(t)=0$. Otherwise the two simultaneous walks are on opposite layers of the same residue. At a given residue switching is possible only upwards or only downwards. If both remain different at the next position neither can have switched. Therefore throughout a run of nonzeros the layers are constant and opposite. Such a run has at most N positions, since at distance N one of the stocks is the other copy's initial value.

At a zero assign the potential $q(s)=5s\bmod8$, except $q(3)=-1$. Along every edge the uncorrected phase advances by one mod 8. For successive zeros separated by d with values s and t,

$$d\le N+q(t)-q(s).$$

To see this, first take t=3. Its unique predecessor is 6, so both copies agreed one step earlier and d=1, s=6. Otherwise when $d\le N$ the uncorrected phase inequality follows by congruence and the range 0 through 7. Correcting a starting 3 only helps. If $d=N+1$, the only possible obstruction is starting potential 7, which requires s=11. The N intermediate nonzeros keep a fixed layer, equal to the starting layer because the Nth position has the starting stock. On the very next step that layer must switch to reach the second copy's layer. But stock 11 has only the edge to 8. Thus 7 is impossible. [Lean](Phase.lean) verifies the edge algebra, gap inequality from the stated local implications and telescoping over finite chains.

Summing successive gaps gives at most N per gap plus a bounded endpoint correction. Every window has a zero within N steps, so the limiting lower density of zeros is at least 1/N. Taking expectations of long finite windows under stationarity gives the bound, since the square is 1 away from zeros.

**Attainment.** For the words B, C, D in the [observer test](observer.md), repeat $C B^{k-1} D B^{k-1}$. Relative to the repeated B sequence C changes the first bit and D the second. A length-N window contains exactly one change except at offsets 1 and N+1 mod 2N, where it has both or neither. Those are the only zeros. [Checks to N=4,096](sharp.csv) retain both offsets and exact variances. The all-N argument is analytical.
