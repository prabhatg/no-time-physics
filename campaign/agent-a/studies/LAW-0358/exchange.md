# A decay interval from work, with attaining spectra

[Protocol](protocol.md) · [Generator](source.py) · [Calibration only](cal.dat) · [Predictor](predict.py) · [Scores](score.log) · [Independent completion theorem](comp.md) · [Extreme spectra](extreme.dat)

## Local hypothesis

In 3+1 dimensions on a supplied metric of signature +−−− let real canonical mediators $Y_j$ couple to six real sources J,
$$
 {\cal L}_{Y}=\sum_j\{\tfrac12(\partial Y_j)^2-\tfrac12 m_j^2Y_j^2
                 +m_jY_j v_j^t J\}.
$$
Every mediator has the same characteristic cone by construction. Set c=ℏ=1, using [0357's arbitrary unit](../LAW-0357/model.md). Assume $4\le m_j\le8$, real residues and no unknown polynomial terms in the primary test. At tree level on flat space use a retarded propagator, or an adiabatic conservative experiment below the first resonance. The clamped exchange action density per squared source amplitude is $\tfrac12 J^t C(s)J$, with
$$
 C(s)=\sum_j v_jv_j^t\,\frac{m_j^2}{m_j^2-s},\qquad
 C(s)-C(0)=s\sum_j\frac{v_jv_j^t}{m_j^2-s}.
$$
This is a finite dispersion relation with positive **matrix** residues. Its transition elements can have either sign. The hypothesis concerns an irreducible exchange between specified sources before dynamical matter is restored. It is not the complete quantum vertex across an open charged threshold.

Take $J_0=.1X$ and $J_{1,2,3}=(|g|/.1)(|L|^2,L^*H+H^*L,|H|^2)$ in the canonical mass basis. $g=-e^{-1}29/945$ uses the Poisson mark coefficient of 0357. The remaining sources are external gauge-invariant loop costs with the reference cost subtracted and divided by its phase derivative. See [metric and probes](probes.md). Bare Maxwell and common charge are inputs. The mass and kinetic measurements come from the previous quadratic model, with charged fields L and H. This is a new local completion of its cubic vertex, not an additive one-loop change to the earlier potential.

An ideal reader can apply each of six basis sources and their fifteen pairwise sums at s=0 and s=−4. It reads twice the exchange contribution to the stationary action for normalized profiles, with the sign of a static potential reversed and known direct terms removed. For each pair subtract the two diagonal readings and halve. The [42 raw values per setting of κ](cal.dat) include signs through interference. No claim is made that an arbitrary charged bilinear can be commanded in a laboratory. This requires extracting source derivatives, including relative signs, from independent preparations. No free inference of F from the mass spectrum. The predictor receives the two symmetric matrices and charged masses. The synthetic generator is published for replication. Separation of code inputs is not an experimental blind.

## Turning on the parent

With $B=C(0),F=C(-4)$ and parent mass 2, fix
$$
 b_X=4+.01 C_{00}(4),\quad
 Z^{-1}=1+.01 C'_{00}(4),\quad
 {\cal M}_{i}=\sqrt Z |g| C_{0i}(4),\quad i=1,2,3 .
$$
The mass condition is imposed separately in each candidate. The observer knows the pole mass, not the bare parameter or Z. Hence this tuning cannot be reused as a measured constraint on $C_{00}$. The formula follows by eliminating Y in the neutral quadratic inverse propagator and normalizing its eigenstate. A common factor cancels only in ratios. In [the explicit check](source.log), the 13-dimensional mass matrix gives $Z=.9993478442$ and the largest dressed mass 8.000319. The [4,8] band is for **clamped exchange**, never for all dressed states.

Supply a stabilizer $+.25(|L|^2+|H|^2)^2$ in the potential. Completing the squares in Y and X at zero loop displacements leaves positive static X stiffness $n=b_X-.01B_{00}$. For $b=B_{1:3,0}$ and $D=B_{1:3,1:3}$ with inclusive indices, a sufficient quartic coefficient is
$$
 \tfrac34(|g|/.1)^2\lambda_{\max}(D+.01bb^t/n).
$$
Indeed the squared norm of the three bilinears is at most $1.5(|L|^2+|H|^2)^2$. Replacing n by 4 gives a uniform sufficient bound since the retuned mass has $n\ge4$. The [evaluated bounds](source.log) are .0178 and .1437 rounded at the generating spectra, virtually unchanged using 4. The stabilizer is an extra input. Nonlinear stability of dynamical gauge probes does not follow. The leading calculation has no real decay to a clamped mediator. There is no demonstrated new stable neutral dark particle.

With $x=C_{01}(4)$ and $y=C_{02}(4)$, the conditional mixed branch satisfies
$$
 P_{\rm mix}/(1-P_{\rm mix})=T(y/x)^2,\qquad T=2p_{LH}/p_{LL}.
$$
These are two-body center-of-mass momenta as in [0357](../LAW-0357/model.md). Count LH and HL separately, LL once. HH is closed. The detector must resolve primary channels before secondary reactions. No inclusivity over hard radiation or assertion of an eternally stable H. The first calibration is set so the static vertex equals that earlier rank-one direction. Momentum transfer can rotate it.

## Exact projection of the calibrated family

Write $A=2F-B$, $a=3/5$, $b=15/17$. On the range of B, the [finite moment construction](comp.md) proves the full target interval
$$
 L_*=\tfrac12(B+BA^{-1}B)\ \preceq C(4)\preceq\
 U_*=\tfrac12\left(B+\frac{(a+b)B-A}{ab}\right).
$$
This uses the truncated matrix moment problem. See [Fritzsche, Kirstein and Mädler](https://arxiv.org/abs/1701.04246) for the general mathematical setting. Here we give a direct construction, numerical witnesses and the application to a decay. Positive scalar residues for mixed vertices would be an incorrect shortcut.

Let $P=(U_*+L_*)/2$ and $D=(U_*-L_*)/2$. Every deviation is $D^{1/2}K D^{1/2}$ with symmetric contraction K. For any real w the extrema of $e_0^t C w$ are
$$
 e_0^t P w\ \pm\ \sqrt{D_{00}\,w^t D w}.
$$
Cauchy–Schwarz gives necessity. A reflection taking one normalized vector to the other or its negative gives equality. The code uses $C=L_*+Wff^tW/(f^tWf)$ for $W=2D$ and f the sum or difference of the two vectors normalized in the W norm. For a zero sum choose the lower endpoint. Since x stays positive, slope r is possible exactly when the interval for $w=e_2-r e_1$ contains zero. Equivalently
$$
 (P_{01}^2-D_{00}D_{11})r^2+2(D_{00}D_{12}-P_{01}P_{02})r+
 P_{02}^2-D_{00}D_{22}\le0.
$$
The roots are positive here. When x can vanish the ratio may be unbounded. The [implementation](predict.py) falls back to [0,1] for unresolved signs. Each ratio endpoint is reconstructed by a local system of seven real modes. The two complete generated matrices at the reference and mirror would each require twelve if every entry at +4 were measured. One new source column alone can never establish that number. The static rank is six and the [rank reduction proof](comp.md) needs at most seven to reproduce any one column.

**Failed forecast.** A generator with all masses 6 gives $F=.9B$. If that single mass were known as a restriction, $C(4)=1.125B$. The reader only had the [4,8] window. An endpoint mixture with weights 7/24 and 17/24 has the same F and B, and other admissible matrix mixtures can rotate the column. The entire branching range is 43.6853–45.7866%, even with exact data. The aligned single-mass prediction sits at the lower *matrix* endpoint, not necessarily the lower *fraction* endpoint.

## Calibration and withheld results

For operator norm errors ≤ε in each measured matrix choose $R=(2\widehat F-\widehat B)^{-1}\widehat B$. Completing the nonnegative block square gives $BA^{-1}B\succeq BR+R^t B-R^t A R$. Thus subtract
$$
 \frac{\epsilon}{2}[(I+R)^t(I+R)+2R^tR]
$$
from the nominal lower matrix, and add $\epsilon[(1+a)(1+b)+2]I/(2ab)$ to the upper. This conservative enlargement needs no independent-error hypothesis. Exact numerical endpoints use 12-significant-figure calibration files. The matrix calculations use floating-point arithmetic. The theorem is exact and the perturbed envelopes are outer sets. The [interval arithmetic](loop.md) concerns the separate scalar calculation.

|Information available|Reference mixed fraction|Mirror mixed fraction|
|---|---:|---:|
|Static only, known band|.311897–.583348|.819462–.908397|
|Exact two settings|.443136–.466518|.865606–.873284|
|ε=.0001|.442636–.466980|.865442–.873431|
|ε=.001|.438145–.471130|.863966–.874749|
|Held out, neutral diagonalization|.454418|.869323|

[Raw predictions](predict.log) · [All held-out matrices](held.dat) · [Numerical checks](score.py). The code independently reconstructs the two bounding spectra for each of the six projections and the branching slope. Each reproduces the three required matrices within $10^{-8}$. The extremizers for different entries need not coexist.

|Reference +4 entry|Lower|Actual|Upper|
|---|---:|---:|---:|
|Parent self response|1.177569|1.202430|1.202660|
|Light density|.739980|.762373|.768326|
|Mixed charge pair|.612107|.631212|.637715|
|Heavy density|.489639|.506560|.513377|
|U(1) probe|1.172982|1.199928|1.204020|
|SU(3) probe|1.158428|1.189315|1.193371|

The reference width .02434 at ε=.0001 passes the .10 criterion. The .76404 alternative lies outside this class. A [stable counterexample](local.md) demonstrates why the no-subtraction premise matters. [A third setting](subtractions.md) offers a test when the unknown contact is affine. [Wave setting uncertainty](probes.md) tests whether the required precision can come from records.
